'''
x=2
ch=0
n=int(input("Enter a number: "))
while x<n:
    if n%x==0:
        ch=1
        break
    x=x+1
if ch==0:
    print("the number is prime")
else:
    print("the number is not prime")
    '''
x=2
ch=0
n=int(input("enter a number: "))
if(n<=1):
    ch=1
while x<=n/2:
    if n%x==0:
        ch=1
        break
    else:
        x=x+1
if ch==0:
    print(n ," number is prime")
else:
    print(n," number is not prime")

