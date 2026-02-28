n=int(input("Enter the number : "))

s=str(n)+str(2*n)+str(3*n)
if len(s)==9 and '0' not in s and len(set(s))==9:
    print(n,"is a fascinating number")
else:
    print(n,"is not a fascinating number")