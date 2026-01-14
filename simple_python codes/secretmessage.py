string1 = input("Enter the first string (letters to remove): ")
string2 = input("Enter the second string (target string): ")

# Filter and print in one line
print("Result:", "".join(char for char in string2 if char not in string1))
