class Car:
    def __init__(self):
        self.color="blue"

c=Car()
c.color="red"
c.milage=50000
print(getattr("milage","N/A"))