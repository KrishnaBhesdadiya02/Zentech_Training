# Inheritance + Polymorphism
# Create Payment with CreditCardPayment, UPIPayment, and PayPalPayment. Each implements pay() differently. 
# Call pay() without checking the concrete type.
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

Payments = [
    CreditCardPayment(),
    UPIPayment(),
    PayPalPayment()
]

for payment in Payments:
    payment.pay(500)