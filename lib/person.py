
# Person class
class Person:
    population = 0

    @classmethod
    def get_population(cls):
       return  cls.population
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.population += 1

    def introduce(self):
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.")

p1 = Person("Cheryl", 60)
p2 = Person("Denno", 67)
print(p1.name)
print(p1.introduce())
print(Person.get_population())

#Student sub class
class Student(Person):
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        super().__init__(name, age)
    def study(self):
        print(f"{self.name} is studying.")

    @staticmethod
    def is_adult(age):
        if age >= 18:
            return True
        else:
            return False

        
    @classmethod
    def from_string(cls, data_string):
        student_id, name, age = data_string.split(",")
        return cls(student_id, name, int(age))

    
student1 = Student(34787, "Cheyl", 20)
student2 = Student(8796, "Terry", 19)
print(student1.student_id)
print(student1.study())
print(student2.student_id)
print(student2.study())
print(student1.is_adult(34))
student_data= "34765,Tyan,90"
student10 = Student.from_string(student_data)
print("student10.name:",student10.name)
print("student10.Id:",student10.student_id)

#Teacher subclass
class Teacher(Person):
    def __init__(self, subject, name, age):
        self.subject = subject
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching {self.subject}")
t1= Teacher ("Math", "Dennis", 67)
print(t1.subject)
print(t1.name)
print(t1.age)
print(t1.teach())

