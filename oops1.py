class banking():
    def __init__(self,balance):
        self.__balance=balance

    def deposite(self,amount):
        self.__balance += amount
        print("Deposite:", amount)

    def withdrawn(self,amount):
        if amount<=self.__balance:
            self.__balance -= amount
        else:
            print("no suffient money")
    def get_balance(self):
        return self.__balance

b1=banking(10000)
b1.deposite(2500)
b1.withdrawn(3500)

print("balance: ", b1.get_balance())
