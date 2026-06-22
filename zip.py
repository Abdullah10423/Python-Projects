students=["ali","abubakr","abdullah"]
grades=[80,75,85]
id=[96,39,25]
for students,grades,id in zip(students,grades,id):
    print(f"{students} having grades {grades} having id {id}")
