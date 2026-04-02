class Employee:
    # name = "harry"
    language = "python"
    salary = 1200000
    
    
harry = Employee()
harry.name = "harry"
print(harry.language, harry.salary)

#here harry is an object
#class ek blueprint hota hai khali form ka once filled it become application of someones

rohan = Employee()
rohan.name = "rohan roro"
print(rohan.name, rohan.salary, rohan.language)

#here name is object/instance attributes and salary and language are class attributes as they directly belong to the class