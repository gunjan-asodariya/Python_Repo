# def city():
#     city_name="surat"
#     return city_name
# print(city())


# #2
# school="codinggita"
# def school_name():
#     global school
#     school="codinggita"
#     return school
# print(school_name())

# #3
# if True:
#     name="gunjan"
# print(name)

# #4
# for i in range(5):
#     name="gunjan"
# print(name)


# #6
# value = 100
# def test():
#     value = 200
#     print(value)
# test()
# print(value)
# #200
# #100

# #7
# clicks = 0
# def click():
#     clicks += 1
# #nothing

# #8
# name = "Asha"
# def show():
#     print(name)
#     name = "Ravi"
# show()
##error  unboundlocalerror


# #9
# def outer():
#     name="gunjan"
#     def inner():
#         nonlocal name
#         name="gunjan"
#         return name
#     return inner()
# New = outer()
# print(New)


# #10
# def list():
#     numbers = [1,2,3]
#     return numbers
# result = list()
# print("original list:-",result)
# result.append(4)
# result.append(5)
# result.append(6)
# result.append(7)
# result.append(6)
# result.append(8)
# result.append(9)
# result.append(8)
# result.append(8)
# result.append(9)
# result.append(8)
# result.append(9)
# result.append(8)
# result.append(9)
# result.append(8)
# print("Updated list:-",result)


# #11
# def counter():
#     count=0
#     def increment():
#         nonlocal count
#         count += 1
#         return count
#     return increment
# Inc=counter()
# print(Inc())
# print(Inc())
# print(Inc())
# print(Inc())

#12
# Predict the output: python     x = 1     def outer():         x = 2         def inner():             x = 3             print(x)         inner()         print(x)     outer()     print(x)

#3
#2
#1


#14

