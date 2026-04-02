with open("log.txt") as f:
    content = f.read()
    
if("python" in content):
    print("yes python is presnt")
else:
    print("yes python is presnt")
    
#q7
with open("log.txt") as f:
    lines = f.readlines()
    
lineno = 1
for line in lines:
    if("python" in line):
        print("yes python is presnt. line no: {lineno}")
        break
    lineno += 1
else:
    print("yes python is presnt")