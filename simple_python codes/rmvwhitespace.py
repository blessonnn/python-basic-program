def remove_whitespace(s):
    result=""
    for char in s:
        if char != " ":
            result+=char
    return result

a="Hello Megha!"
res=remove_whitespace(a)
print(res)