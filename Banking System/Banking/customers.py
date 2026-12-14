from .account import Account
from datetime import datetime

class Customers:
    accounts = {}
    transactions={}
    loan_details = {}
    
    def Login(self,account_number,password):
        account = self.Find_account(str(account_number))
        if not account:
            print("Enter valid account details.")
            return 0
        if account.password != password:
            print("Enter valid account details.")
            return 0
        print("Login Successfully...🎉")
        return 1
         
    def Create_account(self,account_holder, password, initial_balance=0):
        account = Account(account_holder, password, initial_balance)
        account_number = account.account_number #geting account number
        self.accounts[account_number] = account #storing account details
        # if self.register_account(account_number,account):
        print("Account Created Successfully 🎉\nAccount Number:",account.account_number)
        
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

    def Find_account(self,account_number):
        # self.display_accounts()
        if account_number not in self.accounts.keys():
            print(f"{account_number} account doesn't exist.")
            return
        account = self.accounts[account_number]
        if account.IsActive:
            return self.accounts[account_number]
        else:
            print("Account doesn't exist.")

    def close_account(self,account_number):
        if str(account_number) not in self.accounts.keys():
            print("Account doesn't exist.")
            return 0
        else:
            account = self.Find_account(str(account_number))
            if account.loan_taken:
                print("Account closure failed: You have an active loan with pending EMI installments.")
                print("Please clear all outstanding dues before closing your account.")
                return
            if account.balance > 0:
                print("Withdraw remaining balance before closing your account.")
                return 0
            account.IsActive = False
            print(account_number,"account closed successfully.")
            return 1

    def check_balance(self,account_number):
        account = self.Find_account(str(account_number))
        if account:
            return round(account.balance,2)

    def display_account_details(self,account_number):
        account = self.Find_account(str(account_number))
        if account:
            account.display_account_details()

    def deposit(self,account_number,amount):
        account = self.Find_account(str(account_number))
        if account:
            res = account.deposit(amount)
            if res:
                self.track_transactions(account_number,"Deposit",amount)
                self.display_account_details(account_number)

        
    def withdraw(self,account_number,amount):
        account = self.Find_account(str(account_number))
        if account:
            res = account.withdraw(amount)
            if res:
                self.track_transactions(account_number,"Withdraw",amount)
                self.display_account_details(account_number)

    def transfer_money(self,transformer_account,receiver_account,amount):
        transformer = self.Find_account(str(transformer_account))
        receiver = self.Find_account(str(receiver_account))
        if not receiver:
            return
        if transformer_account == receiver_account:
            print("Source account and destination account must be different.")
            return
        if amount <= 0:
            print("Enter valid amount to transfer.")
            return
        if transformer.balance < amount:
            print("Source account has insufficient balance...!")
            return
        transformer.balance -= amount
        receiver.balance += amount
        print(f"{amount} transfered successfully...")
        self.display_account_details(transformer_account)
        self.track_transactions(transformer_account,"Transfered",amount,receiver_account)
        self.track_transactions(receiver_account,"Received",amount,transformer_account)
        return

    def track_transactions(self, account_number, transaction_type, amount, id=None):
        if account_number not in self.transactions:
            self.transactions[account_number] = []
        transaction_record = {"transaction_type": transaction_type, "amount": amount, "user_account": id}
        self.transactions[account_number].append(transaction_record)

    def display_transaction_history(self,account_number):
        if account_number not in self.transactions or not self.transactions[account_number]:
            print("No transactions found for this account.")
            return
        for transaction in self.transactions[account_number]:
            for key, value in transaction.items():
                print(f"{key}: {value}")
            print("-"*20)

    def apply_for_loan(self, bank, account_number,loan_amount,time_period):
        account = self.Find_account(str(account_number))
        if not account:
            return 0
        if bank.process_loan(account, loan_amount, time_period):
            self.track_transactions(account_number,"Loan taken",loan_amount)
            self.display_account_details(account_number)
            if account_number not in self.loan_details:
                self.loan_details[account_number] = []
            loan_detail = {"Loan_amount":account.loan_amount, "Time_period":time_period, "EMI":account.emi_amount, "Date":datetime.now(), "Status":"Active"}
            self.loan_details[account_number].insert(0,loan_detail)

    def display_all_loans(self,account_number):
        loans = self.loan_details[account_number]
        if not loans:
            print("You didn't take any loan yet!")
            return
        print("-"*20)
        for i in loans:
            for key, loan in i.items():
                print(key,":",loan)
            print("-"*20)
        
    def pay_emi(self,bank,account_number):
        account = self.Find_account(str(account_number))
        if not account:
            return 0
        
        amount = bank.pay_emi(account)
        if amount == 1234567890:
            self.loan_details[account_number][0]["Status"] = "Paid"
            # loan = "Paid"
        if amount != 0 and amount != 1234567890:
            self.track_transactions(account_number,"EMI paid",amount)
            self.display_account_details(account_number)
