a=45
b=2
def greet():
    global a
    global b
    a*=3
    b/=5
    c=a*b
    print(a)
    print(b)
    print(c)
greet()