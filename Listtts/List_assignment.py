#1

# num = [1,2,3,4,5]
# print(num[0])
# print(num[len(num) -1 ])

#2

# name = ["gunjan" ,"shiva","raju","bhopo","jalyo"]
# name[1] = "rutank"
# print(name)

#3

# num = [10,20,30,40]
# for numbers in num:
#     print(numbers)

#4

# name = ["gunjan" , "asodariya"]
# name.append("killer")
# print(name)
# name.insert(1,"420")
# print(name)
# name.extend("bapuuu")
# print(name)

#5

# name = ["gunjan" ,"shiva","raju","bhopo","jalyo"]

# name.remove("jalyo")  // remove targeted element
# print(name)
# name.pop() // remove last element
# print(name)

#6

# fruits = ["apple", "banana", "mango", "orange"]
# print ("apple" in fruits)

#7

# fruits = ["apple", "banana", "mango", "orange"]

# print(len(fruits))

#9

# num = [1,2,3,4,5,6,7,8]
# print(num[::2])

#10

# num = [1,2,3,4,5,6,7,8,9]
# print(num[::-1])

#11

# mat = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# print(mat[1][1])

#12

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for row in matrix:
#     for value in row:
#         print(value,end=" ")
#     print()

#13

# matrix = [
#     [10,20],
#     [30,40]
# ]

# sum =0
# for row in matrix:
#     for value in row:
#         sum += value
    
# print(sum)

#14

# matrix1 = [
#     [1, 2],
#     [3, 4]
# ]

# matrix2 = [
#     [5, 6],
#     [7, 8]
# ]

# result = []

# for i in range(2):
#     row = []
#     for j in range(2):
#         row.append(matrix1[i][j] + matrix2[i][j])
#     result.append(row)

# print(result)
# for i in range(2):
#     for j in range(2):
#         print(result[i][j], end="\t")
#     print()



# 1
# num = [12,7,19,4,25]
# print("first:" num[0])
# print(num[len(num)-1] 

#2
# color = ["red", "blue", "green","yellow"]
# print(color[2])


# 3
# items = ["bread","rice","pasta","soup","salad"]
# print(items[len(items)-2])

#4
# score = [60,75,80,90] 
# score[1] = 85
# print(score)

#5
# list = [3,6,9,12,15,18]
# print(list[:3])

#6
# list=["a","b","c","d","e"]
# print(list[2:])


#6...

# alphabets=["a","b","c","d","e","f","g","h"]

# print(alphabets[3:])

#7...
# alphabets=["a","b","c","d","e","f","g","h"]

# print(alphabets[0::2])


#8...
# alphabets=["a","b","c","d","e","f","g","h"]

# print(alphabets[::-1])

#9..
# alphabets = ["a", "b", "c"]

# alphabets.append(["i"])

# print(alphabets)

#10..
# alphabets = ["a", "b", "c"]

# alphabets.extend(["i","j","k","l"])


# print(alphabets)


#11...

# n = int(input())

# numbers = list(map(int, input().split()))

# target = int(input())

# print(numbers.count(target))


#12..

# number=[5,2,4,36,456,5,258,22,1]

# number.sort()

# print(number)

#13...
# nested_list = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(nested_list[1][1])


#14..
# nested_list = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for i in range(len(nested_list)):
#     add=0
#     for j in range(len(nested_list[i])):
#         add+=nested_list[i][j]
#     print(add)

# print()

#15
row = int(input("enter row: "))
cols = int(input("enter cols: "))
matrix = []
for i in range(row):
    list = []
    for j in range(cols):
        elements = int(input)