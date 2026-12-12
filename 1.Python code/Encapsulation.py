class Student:
    def __init__(self, name, age):
        self.name = name #Public variable
        self.age = age
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    def get_balance(self, balance):
        return self.__balance
    def set_balance(self, balance):
        self.__balance = balance

s1 = Student('Kailash', 20)
print(s1.name) #Access anywhere
s1.name ="Cherry"
print(s1.name)

#private varibales
account = BankAccount(1000)
#print(account.__balance)
#print(account.get_balance())

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, balance):
        self.__balance = balance

account = BankAccount(1000)
print(account.get_balance())
account.set_balance(1200)
print(account.get_balance())

