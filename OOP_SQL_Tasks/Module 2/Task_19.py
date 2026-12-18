# Factory Method
# Create PaymentFactory that returns the appropriate payment object for card, upi, or paypal.
from abc import ABC,abstractmethod

class Payment:
    @abstractmethod
    def pay(self,amount)->None:
        pass

class CreditCardPayment(Payment):

    def pay(self,amount):
        print(f"${amount} paid using credit card.")

class UPIPayment(Payment):

    def pay(self,amount):
        print(f"${amount} paid using UPI payment.")

class PayPalPayment(Payment):

    def pay(self,amount):
        print(f"${amount} paid using PayPal.")

class PaymentFactory:

    @staticmethod
    def get_payment_method(payment_type):
        payment_type = payment_type.lower()
        if payment_type == "card":
            return CreditCardPayment()
        elif payment_type == "upi":
            return UPIPayment()
        elif payment_type == "paypal":
            return PayPalPayment()
        else:
            return "Invalid payment method."


factory = PaymentFactory()
card = factory.get_payment_method("Card")
card.pay(500)

upi = factory.get_payment_method("UPI")
upi.pay(900)

pay_pal = factory.get_payment_method("PayPal")
pay_pal.pay(1000)