file = open("opration.txt", "r", encoding="utf-8")
count = 0
total = 0
for line in file:
    text = line.strip()
    if text != "":
        marks = int(text)
        total += marks
        count += 1
file.close()
print("Total: ",total)
if count > 0:
    print("Avrage:",total/count)
else:
    print("No arks available!!!")
