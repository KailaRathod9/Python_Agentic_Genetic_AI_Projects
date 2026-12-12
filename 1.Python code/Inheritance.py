#Inheritance
#Parents -------->Properties(house, land, gold ,cash)
class Parent:
    def house(self):
        print("Parent House")

class Child(Parent):
    def bike(self):
        print("Child Bike")

c = Child() # We are creating object of child class
c.house()
c.bike()
#MRO  -Method Resolution Ordered
#Inheritance Main purpose is code re-usabilty
