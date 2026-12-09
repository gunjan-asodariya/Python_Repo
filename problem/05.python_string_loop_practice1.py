count=1
output=""
word=input("Enter a word:- ").strip()
length=len(word)
for i in range(1,length):
    if word[i] == word[i-1]:
        count+=1
    else:
        output += word[i-1]+str(count)
        count=1
output += word[length-1]+str(count)
print(output)



