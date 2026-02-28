n=int(input("Enter the no: "))
temp=n
digit=len(str(n))
sum=0
while temp>0:
    r=temp%10
    sum=sum+r**digit
    temp=temp//10
if sum==n:
    print(n,"is an Armstrong no")
else:
    print(n,"is not an Armstrong no")