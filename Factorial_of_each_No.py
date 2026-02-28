n=int(input("enter a number:"))

print("the factorial of numbers between 1 and ",n,"is:")
print("number:Factorial")

for i in range(1,n+1):
    cn=i
    fact=1
    for j in range(1,cn+1):
        fact = fact*j
    print(cn,":",fact)