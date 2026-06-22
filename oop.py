#oop
#ecapsulation,inheritance,polymorphism,abstraction
#class,methods,attributes,object
#class----blueprint of objects
#object---instance of class
#encapsulation---in a single unit
#initializer
class Animal:
    #methods
    def __init__(self,name):
        #attributes
        self.name=name
        print(f"my name is {self.name}")
        #objects
a1=Animal("abc")
a2=Animal("ali")
a3=Animal("haroon")

