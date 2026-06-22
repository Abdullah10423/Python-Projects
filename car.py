class Car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def start(self,is_running):
        self.is_running=is_running
        if self.is_running==True:
            print(f"{self.brand} is already running")
        else:
            print(f"the {self.brand} is starting")
    def stop(self,is_running):
        if self.is_running==False:
            print(f"{self.brand} is already turned off")
        else:
            print(f"{self.brand} is turned off")
    def __str__(self):
        return f"{self.brand} with color {self.color}"
a1=Car("toyota","red")
a2=Car("honda","blue")
a1.start(True)
a1.stop(True)
print(a1)
print(a2)