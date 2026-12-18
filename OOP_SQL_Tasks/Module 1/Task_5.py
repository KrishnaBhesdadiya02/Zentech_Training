# Encapsulation & PropertiesCreate a BankAccount class where balance cannot be directly changed to a negative value. 
# Use @property tovalidate it.
class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self,amount):
        if amount < 0:
            print("Please, enter valid balance.Balance can't be nagative..!")
        else:
            self._balance = amount

    def display_account_details(self):
        print("Account holder name:",self.account_holder)
        print("Balance:",self.balance)

b1 = BankAccount("Krishna",5000)
b1.display_account_details()
b1.balance = -2000
print("After changing balance...")
b1.display_account_details()

b1.balance = 2000
print("After changing correct balance...")
b1.display_account_details()
