str1 = "listen"
str2 = "silent"
if len(str1) != len(str2):
    print("False")
else:
    if sorted(str1) == sorted(str2):
        print("True")
    else:
        print("False")
