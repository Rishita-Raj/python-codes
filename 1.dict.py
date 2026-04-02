marks = {
    "harry": 100,
    "shubham":77,
    "rohan": 23
}

print(marks.items())
print(marks.keys())
print(marks.values())

print(marks,type(marks))

print(marks["harry"])

#it is mutable

marks.update({"harry":99,"renu": 88})
print(marks)


print(marks.get("harry"))
print(marks["harry"])

# print(marks.get("harry2")) - prints none
# print(marks["harry2"]) - returns an error