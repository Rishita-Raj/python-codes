def goodDay():
    print("good day")


goodDay()

# functions with argument

def goodDay(name, ending):
    print("good day, " + name)
    print(ending)
    return "ok"


a = goodDay("harry", "thanku")
print(a)
goodDay("rohan", "thank you")