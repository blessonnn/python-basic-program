s=input("Enter a string:").lower()
print(s)
count=0
vowel="aeiou"
for char in s:
    if char in vowel:
        count+=1
print(count)
reveresed=s[::-1]
print(reveresed)