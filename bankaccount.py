
class BankAccount:
    def __init__(self, balance, name, account_password):
        self.__balance = balance
        self.name = name
        self.__account_password = account_password

    def displaybalance(self):
        print("Account holder name:", self.name)
        print("Account balance:", self.__balance)
        print("Account password:", self.__account_password)

    def reset_password(self, new_password):
        self.__account_password = new_password
        print("Password reset successfully!")


# Creating object
balance = BankAccount(10000, "Shubham", "shiv")

# Display account details
balance.displaybalance()

# Reset password
balance.reset_password("12345")

# Display updated details
balance.displaybalance()
