                                #-------------------------------1------------------------------------
# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2)


# 2
# 1
# Stop
# 1
# 2


# def count(n):
#     if n == 0:
#         return

#     count(n + 1)
#when the code will run it will give error because the function will keep calling itself with n+1 and it will never reach the base case of n==0


# def answer(n):
#     if n == 0:
#         return 0

#     n + answer(n - 1)

# print(answer(3))
#typeerror

# def countdown(n):
#     if n ==0:
#         print("Done!")
#         return

#     print(n)
#     countdown(n - 1)
#countdown(5)

# def count(n):
#     if n ==0:
#         return

#     print(n)
#     return count(n - 1)
# count(5)

# def sum_to(n):
#     if n ==0:
#         return 0

#     return n+sum_to(n-1)
# print(sum_to(4))

# def fact(n):
#     if n ==0 :
#         return 1

#     return n*fact(n-1)
# print(fact(5))

# def digit_sum(n):
#     if n ==0:
#         return 0

#     return n%10 +digit_sum(n//10)
# print(digit_sum(1234))

# def srq(base,power):
#     if power == 0:
#         return 1
#     return base*srq(base,power-1)
# print(srq(2,3))

# def count_digit(n):
#     if n == 0 :
#         return 0
#     return 1+count_digit(n//10)
# print(count_digit(1234))

