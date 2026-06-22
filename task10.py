from abc import ABC,abstractmethod
class Animal(ABC):
    def __init__(self,name,species):
        self.name=name
        self.species=species
        zoo_name="the python zoo"
    @abstractmethod
    def make_sound(self):
        pass
    @abstractmethod
    def eat(self):
        pass

class Lion(Animal):
    def __init__(self, name, species):
        self.species=species
        self.name=name
    def make_sound(self):
        print("roar")
    def eat(self):
        print(f"{self.name} eats a large piece of meat")
    def __str__(self):
        return f"{self.name} class lion"
    
class Monkey(Animal):
    def __init__(self, name, species):
        self.species=species
        self.name=name
    def make_sound(self):
        print("ooh ooh aah aah")
    def eat(self):
        print(f"{self.name} eats bananas")
    def __str__(self):
        return f"{self.name} class lion"
        
class Zoo_keeper():
    def __init__(self,name):
        self.name=name

c1=[Lion("abc", "lion"),Monkey("momo","monkey")]
for i in c1:
    print(i)

# d1=Lion("bax", "lion")
# print(d1)


    
    
        
        

        