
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
        params = self.__sanitize_params(payment.get_params())

        return self.__baseUrl + '?' \
            + urllib.parse.urlencode(params) \
            + '&signature=' + urllib.parse.quote_plus(self.__signatureHandler.sign(params))

    def __sanitize_params(self, params):
        """
        Remove signature delimiter from parameter keys and string values

        :param params:
        :return:
        """
        if isinstance(params, dict):
            return {self.__sanitize_params(key): self.__sanitize_params(value) for key, value in params.items()}
        if isinstance(params, list):
            return [self.__sanitize_params(value) for value in params]
        if isinstance(params, str):
            return params.replace(SignatureHandler.ITEMS_DELIMITER, '')

        return params
