n=int(input("enter number of element="))
items=[]
thistuple=()
for i in range(n):
    value=(input(f"enter elemnt {i+1}="))
    items.append(value)
    thistuple=tuple(items)

print("This tuple is=",thistuple)
print("Length of tuple=",len(thistuple))
