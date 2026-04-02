a = 89 #global

def fun(): 
    # global a
    a = 3 #local
    print(a)


fun()
print(a)