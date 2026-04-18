user=input("enter number sepereted by space=")
thistuple=tuple(int(x) for x in user.split())
num=int(input("enter number to count="))
x=thistuple.count(num)

print("count=",x)
