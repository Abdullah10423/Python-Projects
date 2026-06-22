#used to hide complex data
from abc import ABC,abstractmethod

class paymentmethod(ABC):
    def __init__(self):
        pass 
    @abstractmethod
    def pay(self,amount):
        pass
class Credit_card(paymentmethod):
    def __init__(self):
        print(f"Paid $ {self.amount} using Credit Card")

    def pay(self,amount):
        self.amount=amount
    
class Paypal(paymentmethod):
    def __init__(self):
        print(f"paid $ {self.amount} using Pay Pal")
    def pay(self, amount):
        self.amount=amount
method=[Credit_card(),Paypal()]
print(method)