#polymorphism
class Cat:
    def sound(self):
        return "meow"
class Dog:
    def sound(self):
        return "woof"
cat=Cat()
dog=Dog()
def make_sound(animal):
    print(animal.sound())

make_sound(cat)
make_sound(dog)