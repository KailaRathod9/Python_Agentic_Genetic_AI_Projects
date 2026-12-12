class Parent:
    def cash(self):
        print("Parent Cash")

    def bike(self):
        print("Parent Bike")

class Child(Parent):
    def bike(self):
        super().bike()
        print("Child Bike Royal Enfield")

obj =Child()
obj.cash()
obj.bike()


#Method Overloading
class Calculator:
    def add(self,a,b):
        return a+b

    def add(self,a,b,c):
        return a+b+c

calc = Calculator()

print(calc.add(10,20,30))
 #print(calc.add(1,2)) #Method Overloading Not supported by Python