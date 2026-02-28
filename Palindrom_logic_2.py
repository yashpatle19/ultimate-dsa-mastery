s1=input("enter a string:")
s2=""
for i in s1:
    s2=i+s2
if s1==s2:
    print("the string is palindrome")
else:
    print("the string is not palindrome")