class BankAccount:
    def __init__(self,balance,name,account_password):
        self.__balance =balance
        self.name = name
        self.__account_password = account_password
    def displaybalance(self):
        print("Account holder name:",self.name)
        print("Account balance:",self.__balance)
        print("account password:",self.__account_passwordaccount)
  
balance= BankAccount(10000,"shubham")
balance.displaybalance()

balance.__balance
  