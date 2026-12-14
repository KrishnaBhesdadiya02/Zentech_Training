import re
from Banking.bank import Bank
from Banking.customers import Customers    

name_pattern = r"^(?=(?:.*[a-zA-Z]){2})[a-zA-Z ]+$"
pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[_@$])[A-Za-z\d_@$]{8,}$"
customer = Customers()
bank = Bank()
while True:
    print("1.Login into your account")
    print("2.Create an account")
    # print("3.Display all accounts")
    print("3.Exit")
    choice = int(input("Enter your choice:"))
    match choice:
        case 1:
            an = int(input("Enter account number:"))
            password = input("Enter password:")
            if customer.Login(an,password):
                while True:
                    print("1.Deposit money")
                    print("2.Withdraw money")
                    print("3.Transfer money")
                    print("4.Check balance")
                    print("5.Apply for loan")
                    print("6.Pay EMI")
                    print("7.Display account details")
                    print("8.Display transaction history")
                    print("9.Close account")
                    print("10.Logout")
                    n = int(input("Enter what you want to perform:"))
                    match n:
                        case 1:
                            amount = int(input("Enter amount to deposit:"))
                            customer.deposit(an,amount)
                        case 2:
                            amount = int(input("Enter amount to withdraw:"))
                            customer.withdraw(an,amount)
                        case 3:
                            re_ac = int(input("Enter receiver's account number:"))
                            amount = int(input("Enter amount to transfer:"))
                            customer.transfer_money(an,re_ac,amount)
                        case 4:
                            print("Balance:",customer.check_balance(an))
                        case 5:
                            amount = int(input("Enter loan amount:"))
                            months = int(input("Enter time period (in months):"))
                            customer.apply_for_loan(bank,an,amount,months)
                        case 6:
                            customer.pay_emi(bank,an)
                        case 7:
                            customer.display_account_details(an)
                        case 8:
                            customer.display_transaction_history(an)
                        case 9:
                            customer.close_account(an)
                            break
                        case 10:
                            break
                        case _:
                            print("Enter valid choice.")

        case 2:
            name = input("Enter your name:")
            if not name or name.isspace():
                print("Please, enter your name..")
            elif not re.fullmatch(name_pattern,name):
                print("Enter valid name..!")
            else:
                ps = input("Enter Password:")
            if not re.fullmatch(pattern, ps):
                print("Invalid Password..!")
            else:   
                balance = int(input("Enter balance:"))
            if balance < 0:
                print("Enter valid balance..!")
            else:
                customer.Create_account(name,ps,balance)
        # case 3:
        #     customer.display_accounts()
        case 3:
            break
        case _:
            print("Enter valid choice.")
