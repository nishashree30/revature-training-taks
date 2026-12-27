
s = "abcabcbb"
max_length = 0
for i in range(len(s)):
    sub = ""
    for j in range(i, len(s)):
        if s[j] in sub:
            break
        else:
            sub = sub + s[j]
        if len(sub) > max_length:
            max_length = len(sub)
print("Longest Substring Length:", max_length)
