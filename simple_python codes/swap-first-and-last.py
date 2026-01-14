s = input()
if len(s) <= 1:
    print(s)
else:
    result = s[-1] + s[1:-1] + s[0]
    print(result)
