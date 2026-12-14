import uuid

class Account:

    def __init__(self,account_holder, password, initial_balance=0):
        self.account_holder = account_holder
        self.account_number =  str(uuid.uuid4().int)[:10]
        self.bank_name = "HDFC Bank"
        self.balance = int(initial_balance)
        self.password = password
        self.loan_taken = False
        self.loan_amount = 0
        self.emi_amount = 0
        self.remaining_months = 0
        self.IsActive = True

    def deposit(self,amount):
        if amount <= 0 :
            print("Enter valid amount.")
            return 0
        self.balance += amount
        print(f"{amount} deposited successfully!")
        return 1

    def withdraw(self,amount):
        if amount <= 0 :
            print("Enter valid amount.")
            return 0
        if amount > self.balance:
            print("Insufficient balance...!")
            return 0
        self.balance -= amount
        print(f"{amount} withdraw successfully!")
        return 1

    def display_account_details(self):
        print("Account number:",self.account_number)
        print("Account holder name:",self.account_holder)
        print("Account balance:",round(self.balance,2))
        print("Bank Name:",self.bank_name)
        print("Loan: ","Taken" if self.loan_taken else "Not taken")
        if self.loan_taken:
            print("Loan amount:",self.loan_amount)
            print("EMI:",self.emi_amount)
            print("Remaining months to pay EMI:",self.remaining_months)

