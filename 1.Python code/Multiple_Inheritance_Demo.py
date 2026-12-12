class Father:
    def father_property(self):
        print("I am father property")

class Mother:
    def mother_property(self):
        print("I am mother property")

class Child(Father, Mother):
    def child_property (self):
        print("I am child property")

obj = Child()
obj.father_property()
obj.mother_property()
obj.child_property()