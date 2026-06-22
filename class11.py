class Shape:
    def __init__(self):
        pass
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
        
    def area(self):
        return 3.14*self.radius*self.radius
    def __str__(self):
        return f"the output of circle is {self.area()}"
class Rectangle(Shape):
    def __init__(self,width,height):
        self.width=width
        self.height=height

    def area(self) :  
        return self.width*self.height
    def __str__(self):
        return f"the output of rectangle is {self.area()}"
class Triangle(Shape):
    def __init__(self,base,height):
        self.base=base
        self.height=height

    def area(self):
        return 0.5*self.base*self.height
    def __str__(self):
        return f"the output of triangle is {self.area()}"
c1=[Circle(4),Rectangle(5,7),Triangle(5,5)]
for i in c1:
    print(i)

        
        