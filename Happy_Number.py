n=int(input("Enter the number :"))
seen=set()
while n!=1 and n not in seen:
    seen.add(n)
    sum_sq=0
    while n>0:
        digit=n%10
        sum_sq+=digit**2
        n//=10
    n=sum_sq
if n==1:
    print("Happy Number")
else: 
    print("Not a Happy Number")