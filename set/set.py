# fruits = {"apple", "pear"}
# fruits.add("mango")
# fruits.add("apple")
# fruits.update(["orange", "pear"])
# print(fruits)


a = {1, 2, 3 , 4}
b = {3,4,5}
print(a.union(b))
print(a | b)
print(a.intersection(b))
print(a & b)

print(a-b)
print(b-a)
print(a ^ b)
print(a.symmetric_difference(b))