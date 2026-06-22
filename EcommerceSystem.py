class Product:
    def __init__(self,product_id,name,price):
        self.product=product_id
        self.name=name
        self.price=price
    def display(self):
        return f"{self.name}-$-{self.price}"
class Cart:
    def __init__(self):
        self.products=[]
    def add_product(self,product):
        self.products.append(product)
        print(f"{product} added to cart")
    def calculate(self):
        return sum(product.price for product in self.products)
    def show_cart(self):
        print("Cart Items")
        for product in self.products:
            print(product.display())
            print(f"Total={self.calculate}")
class Customer:
    def __init__(self,customer_id,name):
        self.customer_id=customer_id
        self.name=name
        self.cart=Cart()
    def add_to_cart(self,product):
        self.cart.add_product(product)
class Payment:
    def __init__(self,amount):
        self.amount=amount
    def payment_process(self):
        print(f"payment of {self.amount} processed succesfully")
class Order:
    order_counter=1
    def __init__(self,customer):
        self.order_id=Order.order_counter
        Order.order_counter+=1
        self.customer=customer
        self.products=customer.cart.products.copy()
        self.total_amount=customer.cart.calculate()
    def generate_invoice(self):
        print("INVOICE")
        print(f"order ID: {self.order_id} ")
        print(f"customer:{self.customer}")
        print("Products:")
        for product in self.products:
            print(f"{product.name}:{product.price}")
        print(f"Total Amount:{self.total_amount}")
    def checkout(self):
        payment=Payment(self.total_amount)    
        payment.payment_process()
        self.generate_invoice()

Product1=Product(101,"laptop",8000)
Product2=Product(102,"Mouse",2000)
Product3=Product(103,"keyboard",5000)

customer=Customer(1,"ali")
customer1=Customer(1,"ahmed")
customer1.add_to_cart(Product1)
customer.add_to_cart(Product2)
customer.add_to_cart(Product3)
customer1.cart.show_cart()
customer.cart.show_cart()
order=Order(customer)
order1=Order(customer1)
order.checkout()
order1.checkout()