n=int(input("enter numbers of element="))
items=[]
thistuple=()
for i in range(n):
    value=input(f"enter element{i+1}=")
    items.append(value)
    thistuple=tuple(items)

print("This is tuple=",thistuple)
print("This is 4 index element=",thistuple[4])
print("This is -1 index element=",thistuple[-1])
print("This is 2 to 5 index element=",thistuple[2:5])
print("This tuple show only 4 index element= ",thistuple[:4])
print("This tuple start index 2=",thistuple[2:])
print("This tuple start -4 index and end -1=",thistuple[-4:-1])


