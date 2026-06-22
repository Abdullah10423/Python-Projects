class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def introduce(self):
        print(f"my name is {self.name} and my age is {self.age}")
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject=subject
    def teach(self):
        print(f"I teach {self.subject}")
class PythonTrainer(Teacher):
    def __init__(self, name, age, subject, experience):
        super().__init__(name, age, subject)
        self.experience=experience
    def trainer_info(self):
        print(f"I have {self.experience} years of Python")
trainer=PythonTrainer("ali",30,"Python",5)
trainer.introduce()
trainer.teach()
trainer.trainer_info()
        
    

