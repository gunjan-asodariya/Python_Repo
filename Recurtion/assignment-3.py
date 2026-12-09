# 1
# def hello(n):
#     if n == 0:
#         return
#     print("Hello")
#     hello(n - 1)

# hello(5)

#2
# def even(n):
#     if n < 2:
#         return
#     even(n - 1)
#     if n %2==0:
#         print(n,end=" ")
# even(10)

#3
# def sum_of_odd_numbers(n):
#     if n <= 0:
#         return 0
#     if n % 2 ==1:
#         return n + sum_of_odd_numbers(n - 1)
#     else:
#         return sum_of_odd_numbers(n - 1)
# print(sum_of_odd_numbers(10))

#4
# def num(n,target):
#     if n=="":
#         return 0
#     if int(n[0])==target:
#         return 1+num(n[1:],target)
#     return num(n[1:],target)
# a="52525"
# print(num(a,5))

#5...
# def product(n):
#     if n==0:
#         return 1
#     digit=n%10
#     return digit * product(n//10)
# print(product(456))

#6...
# def first_number(n):
#     if n<10:
#         return n
#     return first_number(n//10)
# print(first_number(543))

    

#7..
# def check(number,target):
#     if number==0:
#         return False
#     if number%2==0:
#         return True
#     return (number//10,target)
# print(check(8755464,5))


#8...
# def count(s):
#     if s =="":
#         return 0 
#     return 1+ count(s[1:])
# print(count("ved"))


     
#9...
# def count_vowels(s):
#     if s == "":
#         return 0
#     if s[0] in "aeiou":
#         return 1 + count_vowels(s[1:])
#     else:
#         return count_vowels(s[1:])
# print(count_vowels("education"))


#10..
def palindrome(s):
    if s=="":
        return 0
    reverse= ""+s[::-1]
    if reverse==s:
       print( True)
    else:
        print("False")   
(palindrome("cat"))