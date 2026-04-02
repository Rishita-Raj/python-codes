class Employee:
    language = "python"
    salary = 1200000
    
    
    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")
    
    @staticmethod
    def greet():
        print("good morning")
    
harry = Employee()
harry.name = "harry"
# print(harry.language, harry.salary)
# harry.getInfo()
Employee.getInfo(harry)