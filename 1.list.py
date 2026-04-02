#list are containers in python to store a set of values of any data type.

friends = ["apple","orange", 5, 4774.22, False, "akash", "no"]

print(friends[0]) #list can be immutable unlike string
friends[0] = "graphes"

print(friends[0])
print(friends[1:4])


friends.append("harry")
print(friends)

l1 = [1,8,9,4,6,0]
# l1.sort()
# l1.reverse()
# l1.insert(3,44555) #index,insert

print(l1.pop(3))
print(l1)

