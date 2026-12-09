# #1. 
# a=input("enter a string ")
# uppercase=0
# lowercase=0
# digits=0
# spaces=0
# characters=0
# for i in a:
#     if i.isupper():
#         uppercase+=1
#     elif i.islower():
#         lowercase+=1
#     elif i.isdigit():
#         digits+=1
#     elif i == " ":
#         spaces+=1
#     else:
#         characters+=1
# print("uppercase is:",uppercase)
# print("lowercase is:",lowercase)
# print("digits is:",digits)
# print("spaces is:",spaces)
# print("character is:",characters) 

# high=max(uppercase,lowercase,digits,spaces,characters)
# if [uppercase,lowercase,digits,spaces,characters].count(high) > 1:
#     print("Tie")
# elif uppercase == high:
#     print("highest uppercase is:")
# elif lowercase == high:
#     print("highest: lowercase is")
# elif digits  == high:
#     print("highest: digits is ")
# elif spaces == high:
#     print("highest: spaces is ")
# elif characters == high:
#     print("highest: character is ")  


# #2..

# fail=0
# pass1=0
# good=0
# exellent=0


# for i in range(10):
#     marks=int(input("enter hour marks:"))
#     if marks>100:
#         A="enter a valid marks"

#     if marks>75:
#         A="Exellent."
#         excellent+=1
#     elif marks>50:
#         A="GOOD"
#         good+=1

#     elif marks>35:
#         A="pass"
#         pass1+=1
#     else:
#         A="fail"
#         fail+=1
#     print(A)    

# print ("fail:",fail)
# print("pass:",pass1)
# print("good",good)
# print("Exellent:",excellent)



# #3.
# sentence=input("enter a sentence: ")
# words=sentence.split()

# highest_score=-1
# highest_word= ""

# for range in words:
#     score=0

#     for i in range:
#         if i in "hbfhwb":
#             score+=2
#         elif i.isalpha():
#             score+=1
#         elif i.isdigit():
#             score+=3
#         else:
#             score+=4

#     print(range,"=",score)

#     if score > highest_score:
#         highest_score=score
#         highest_word=range

# print("highest scoring word:",highest_word)
# print("highest score:",highest_score) 



#4
# for i in range(5):

#     password = input("Enter password: ")

#     count = 0

    
#     if len(password) >= 8:
#         count = count + 1

    
#     for i in password:
#         if i >= 'A' and i <= 'Z':
#             count = count + 1
            
    
#     for i in password:
#         if i >= 'a' and i <= 'z':
#             count = count + 1
            

    
#     for i in password:
#         if i >= '0' and i <= '9':
#             count = count + 1
            

    
#     for i in password:
#         if i in "!@#$%^&*":
#             count = count + 1
            
  
#     if count == 5:
#         print("Strong")
#     elif count >= 3:
#         print("Medium")
#     else:
#         print("Weak")



#5.
# sentence=input("enter sentence:")
# short=0
# medium=0
# long=0
# words=sentence.split()

# for word in words:
#     length=len(word)

#     print(word, "=",length)
#     if length<=3:
#         print("short")
#         short+=1

#     if length>=4:
#         print("medium")
#         medium+=1

#     if length>6:
#         print("long")
#         long+=1

# print("in sentence short :",short)

# print("in sentence medium :",medium)

# print("in sentence long :",long)


# #6.
# even=0
# odd=0
# count=0
# highest=0
# for i in range(5):

#     num=input("enter a number")

#     for digit in num:
#         if int(digit)%2==0:
#             print("even")
#             even+=1

#         if int(digit)%2!=0:
#             print("odd")
#             odd+=1

#     print("even digits:",even)
#     print("odd digits:",odd)

# if even>odd:
#     print("even is more  than odd")
# elif even<odd:
#     print("odd is more  than evn")    
# else:
#     print("both are equl")   
# print()

# #7.

# text=input("enterv a string")

# for char in text:
#     count=0

#     for x in text:
#         if char == x:
#             count +=1
#     if count > 1:

#         if count == 2:
#             print(char,count,"Duplicate") 

#         elif count == 3 or count == 4:
#             print(char,count,"repeated")
#         else:
#             print(char,count,"Highest Repeated")

# #8
# total=0
# budget=0
# regular=0
# premium=0
# luxury=0

# for i in range(8):
#     price=float(input("enter product price:"))

#     total= total + price

#     if price < 500:
#         print("budget")
#         budget+=1

#     elif price<2000:
#         print("reguler")
#         reguler+=1

#     elif price < 5000:
#         print("premium")

#     elif price >5000:
#         print("Luxury")    

# average= total/8

# print("Total amount:", total)
# print("Budget products:", budget)
# print("Regular products:", regular)
# print("Premium products:", premium)
# print("Luxury products:", luxury)
# print("Average price:", average)


#10.
# n=int(input("enter a number:"))

# for i in range(1+n+1):
#     for j in range(1,i+1):

#         if j%3==0 and j%5==0:
#             print("z",end=" ")

#         elif j%3==0:
#             print("x",end=" ")
#         elif j%5==0:
#             print("y",end=" ")

#         else:
#             print(j,end=" ")

#     print()

#11.






           


                    
                      

