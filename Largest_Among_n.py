list=[]
size=int(input("enter the size o list you wnat:"))
for i in range(size):
    n=int(input("enter a number:"))
    list.append(n)
print("largest number is:",max(list))