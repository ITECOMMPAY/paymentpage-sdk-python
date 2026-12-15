
from payment_page_sdk.payment import Payment
from payment_page_sdk.payment_page import PaymentPage
from payment_page_sdk.signature_handler import SignatureHandler
from datetime import datetime
from urllib import parse as urlparse
import unittest


class PaymentPageTest(unittest.TestCase):
    compare_url = \
        'http://test.test/pay?best_before=2055-05-05T00%3A00%3A00&interface_type=%7B%22id%22%3A%2024%7D&project_id=1&payment_id=test-payment&signature=' \
        + 'q69mSGul5x6KACTn0Vl%2BX6N4hH1lL45yQiEbmLzJvNoJ1hwkBuiEv%2FLLpJuyLWtIrgU7%2Bq0TAUO0f%2Bai0bqjKQ%3D%3D'
    compare_url_with_semicolons = \
        'http://test.test/pay?best_before=2055-05-05T00%3A00%3A00&interface_type=%7B%22id%22%3A%2024%7D&project_id=1&payment_id=test-payment' \
        + '&payment_description=Order123&customer_first_name=JohnDoe&signature=' \
        + 'vTTR9di8WOfRyRHqU896LHDEayzDdjUOK42pPcqX%2BxtR11fj5pkSg6q021k2Y0stn65U7rICtHBnxA1tNn2ZHA%3D%3D'
    secret = 'qwerty'

    @classmethod
    def setUp(cls):
        signature_handler = SignatureHandler(cls.secret)
        cls.payment_page = PaymentPage(signature_handler, 'http://test.test/pay')

    def test_get_url(self):
        payment = Payment('1', 'test-payment')
        payment.best_before = datetime(2055, 5, 5)
        self.assertEqual(
            urlparse.parse_qs(urlparse.urlparse(self.compare_url).query),
            urlparse.parse_qs(urlparse.urlparse(self.payment_page.get_url(payment)).query)
        )

    def test_get_url_with_semicolons(self):
        payment = Payment('1', 'test-payment')
        payment.best_before = datetime(2055, 5, 5)
        payment.payment_description = 'Order;123;'
        payment.customer_first_name = 'John;Doe'
        self.assertEqual(
            urlparse.parse_qs(urlparse.urlparse(self.compare_url_with_semicolons).query),
            urlparse.parse_qs(urlparse.urlparse(self.payment_page.get_url(payment)).query)
        )

    def test_array_param_raises(self):
        payment = Payment('1', 'test-payment')
        payment.payment_description = ['a', 'b']
        with self.assertRaises(ValueError) as ctx:
            self.payment_page.get_url(payment)
        self.assertIn('payment_description', str(ctx.exception))
