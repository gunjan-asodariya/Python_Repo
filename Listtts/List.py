# numbers = [10,20,30,40]
# result = numbers.append([60,70])
# print(result,numbers)



# numbers = [10,20,30,40]
# numbers.insert(-3,60)
# print(numbers)



# numbers = [10,20,30,40]
# numbers.extend([50,60])
# print(numbers)


# numbers = [10,20,30,40]
# numbers.remove(20)
# print(numbers)


# numbers = [10,20,30,40]
# last_value = numbers.pop()
# print(last_value)
# print(numbers)

# removed = numbers.pop(0)
# print(removed)
# print(numbers)

# numbers = [10,20,30,40]
# del numbers[1]
# print(numbers)

# numbers = [10,20,30,40]
# numbers.clear()
# print(numbers)

# numbers = [10,20,30,40]
# numbers.index(20)
# print(numbers)

# numbers = [10,20,10,10,30,40]
# numbers.count(10)
# print(numbers)

# matrix =[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# print(matrix[1])
# print(matrix[0])
# print(matrix[1][0])

# import copy 
# matrix = [10,20,30,[10,20],40]
# new_list = matrix.copy()
# matrix[1] = 70
# matrix[3][0] = 60
# print(matrix)
# print(new_list)

# row = int(input("enter row: "))
# cols = int(input("enter cols: "))
# matrix = []
# for i in range(row):
#     list = []
#     for j in range(cols):
#         num = int(input(f"Enter element {i},{j}: "))
#         list.append(num)
#     matrix.append(list)

# for i in range(row):
#     for j in range(cols):
#         print(matrix[i][j],end="                 ")
#     print()