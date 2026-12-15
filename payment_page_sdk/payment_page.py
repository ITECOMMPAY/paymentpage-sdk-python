import urllib.parse
from payment_page_sdk.signature_handler import SignatureHandler
from payment_page_sdk.payment import Payment


class PaymentPage(object):
    """Class PaymentPage for URL building

    Attributes:
        __baseUrl - Base URL for payment
        __signatureHandler - Signature Handler (check, sign)
    """
    __baseUrl = 'https://paymentpage.ecommpay.com/payment'
    __signatureHandler = None

    def __init__(self, signature_handler: SignatureHandler, base_url: str = ''):
        """
        PaymentPage constructor

        :param signature_handler:
        :param base_url:
        """
        self.__signatureHandler = signature_handler

        if base_url:
            self.__baseUrl = base_url

    def get_url(self, payment: Payment) -> str:
        """
        Get full URL for payment

        :param Payment payment:
        :return:
        """
        params = payment.get_params()
        self.__validate_params(params)
        params = self.__sanitize_params(params)

        return self.__baseUrl + '?' \
            + urllib.parse.urlencode(params) \
            + '&signature=' + urllib.parse.quote_plus(self.__signatureHandler.sign(params))

    @classmethod
    def __validate_params(cls, params, path=''):
        """
        Payment Page accepts only scalar values, arrays are not supported

        :param params:
        :param path:
        :return:
        :raises ValueError: if an array is found in params
        """
        if isinstance(params, dict):
            for key, value in params.items():
                cls.__validate_params(value, f'{path}.{key}' if path else str(key))
        elif isinstance(params, (list, tuple, set)):
            # SignatureHandler keeps its own array handling for callback verification
            raise ValueError(
                f'Parameter {path!r} has unsupported type {type(params).__name__}: '
                f'Payment Page accepts only scalar values. '
                f'Serialize it to a string (e.g. json.dumps or Base64) before passing it to Payment.'
            )

    def __sanitize_params(self, params):
        """
        Remove signature delimiter from parameter keys and string values

        :param params:
        :return:
        """
        if isinstance(params, dict):
            return {self.__sanitize_params(key): self.__sanitize_params(value) for key, value in params.items()}
        if isinstance(params, str):
            return params.replace(SignatureHandler.ITEMS_DELIMITER, '')

        return params
