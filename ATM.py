class Bankaccount:
    def __init__(self,name,balance=0):
        self.name=name
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        
    def withdraw(self,amount):
        self.amount=amount
        if self.balance>amount:
            self.balance-=amount
        else:
            print("cant deduct money")
    def __str__(self):
        return f"account for {self.name} with balance {self.balance}"
    
my_obj=Bankaccount("abdullah")
my_obj.deposit(10000)
my_obj.withdraw(500)
print(my_obj)
    