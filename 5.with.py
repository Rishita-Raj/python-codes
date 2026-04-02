f = open("file.txt")

print(f.read())

f.close()
#the same using with state

with open("file.txt") as f:
    print(f.read())
    
    # you dont have to close the file specialiiy
    