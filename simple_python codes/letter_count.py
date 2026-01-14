text=input("Enter the text :")
character=input("Enter the character :")
count=0
for c in text:
    if c == character:
        count+=1
print(count)