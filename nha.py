class BankAccount:
    # constructor
    def __init__(self, name, balance, secret):
        self.name = name
        self.__balance = balance
        self.__secret = secret

    # method
    # check balance
    def check_balance(self, secret):
        if secret == self.__secret:
            print(f'Hello {self.name} Your remaining balance is {self.__balance}')
        else:
            print("Invalid secret name")

    # withdraw
    def withdraw(self):
        amount = input("Input ammount to widthraw: ")
        secret = input("Input secret number: ")
        if secret == self.__secret:
            remain = self.__balance - float(amount)
            if remain < 0:
                print("លុយអត់គ្រប់")
            else:
                self.__balance = remain
                print("Withdrawal successfully. Your remain balance is", self.__balance)
        else:
            print("Invalid Secret Name")

# Creating instances
dara = BankAccount('Dara', 20000, '123')
pisey = BankAccount('pisey', 30000, '1234')

# Checking balances
dara.check_balance(secret='123')
pisey.check_balance(secret='1234')

print("======================================")

# Testing withdrawal
dara.withdraw()