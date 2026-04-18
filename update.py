n=int(input("enter numbers of element="))
items=[]
thistuple=()
for i in range(n):
    value=(input(f"enter elements {i+1}="))
    items.append(value)
    thistuple=tuple(items)

print("original tuple=",thistuple)
temp=list(thistuple)


index=int(input(f"enter the index (0 to {n-1})you wnat to change="))
new=input("enter the new value=")
temp[index]=new
thistuple=tuple(temp)
print("update tuple=",thistuple)