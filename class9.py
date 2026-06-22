list1=["python","c","java","c++"]
#append(adds item in the last)
list1.append("js")
print(list1)
#insert (adds element at a specific position)
list1.insert(3,"go")
print(list1)
#remove 
list1.remove("go")
print(list1)
#pop (removes last element by default)
list1.pop()
print(list1)
del list1[2]
print(list1)