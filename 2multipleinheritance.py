class Employee:
    company = "ITC"
    name = "default name"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.company}")

class Coder:
    language = 'PYTHON'
    def printLanguage(self):
        print(f"out of all the language here is your language: {self.language}")


class Programmer(Employee, Coder):
     company = "ITC Infotech"
     def showLangugae(self):
        print(f"The name is {self.name} and he is good with  {self.language} language")
        
a = Employee()
b = Programmer()

b.show()
b.printLanguage()
b.showLangugae()