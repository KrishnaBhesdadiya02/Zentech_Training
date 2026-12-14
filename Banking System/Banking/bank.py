from .account import Account

class Bank:
    def __init__(self):
        self.bank_balance = 10000000
        self.interest_rate = 7.0
        self.min_loan_amount = 10000
        self.max_loan_amount = 500000
        self.min_months = 6

    def total_bankBalance(self):
        print("Bank Balance:",self.bank_balance)
    
    def calculate_emi(self,principal,months):
        monthly_rate = (self.interest_rate/12)/100
        emi = (principal * monthly_rate * ((1 + monthly_rate) ** months)) / (((1+monthly_rate) ** months) -1)
        return round(emi,2)

    def process_loan(self, account, amount, months):
        if account.loan_taken:
            print("Loan rejected: You already have an active loan.")
            return 0

        if amount < self.min_loan_amount or amount > self.max_loan_amount:
            print(f"Loan amount must be between {self.min_loan_amount} and {self.max_loan_amount}.")
            return 0

        if months < self.min_months:
            print(f"Minimum loan duration is {self.min_months} months.")
            return 0

        if account.balance < (amount * 0.10):
            print("Loan rejected: Insufficient account balance for eligibility.")
            return 0
        
        if amount > self.bank_balance:
            print("Loan rejected: Bank has insufficient funds.")
            return 0

        emi = self.calculate_emi(amount, months)
        self.bank_balance -= amount
        account.balance += amount

        account.loan_taken = True
        account.loan_amount = amount
        account.emi_amount = emi
        account.remaining_months = months

        print(f"Loan of {amount} approved at {self.interest_rate}% for {months} months!")
        print(f"Monthly EMI: {emi}")
        return 1

    def pay_emi(self, account):
        if not account.loan_taken or account.remaining_months <= 0:
            print("No active loan found for this account.")
            return 0

        if account.balance < account.emi_amount:
            print(f"Insufficient balance to pay EMI of {account.emi_amount}.")
            return 0

        account.balance -= account.emi_amount
        self.bank_balance += account.emi_amount
        account.remaining_months -= 1

        print(f"EMI of {account.emi_amount} paid! Remaining months: {account.remaining_months}")
        emi = account.emi_amount

        if account.remaining_months == 0:
            account.loan_taken = False
            account.loan_amount = 0
            account.emi_amount = 0
            print("Congratulations! Your loan is fully paid off.")
        return emi





























    def register_account(self,account_number,account_info):
        if account_number in self.accounts:
            print(f"Account {account_number} already exist.")
            return 0
        self.accounts[account_number] = account_info
        return 1

    def display_accounts(self):
        if not self.accounts:
            print("No accounts available.")
            return
        else:
            for key,account in self.accounts.items():
                print("Account number:",account.account_number)
                print("Account holder name:",account.account_holder)
                print("Account balance:",account.balance)
                print("Bank Name:",account.bank_name)
                print("Loan: ","Taken" if account.loan_taken else "Not taken")

    
    
