n=int(input("enter number of element="))
items=[]
thistuple=()        
for i in range(n):
    value=(input(f"enter value in {i+1}="))
    items.append(value)
    thistuple=tuple(items)

print("your tuple is=",thistuple)
    
