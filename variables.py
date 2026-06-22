#local,global (scope)
#nested functions
def outer():
    print("outer")
    def inner():
        print("inner")

    inner()

    
outer()

x=4
def greet():
    global x
    y=6
    x+=3
    print(x)
    print(y)

greet()
