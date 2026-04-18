n = int(input("enter numbers of element="))
items = []
thistuple = ()

# Create tuple from user input
for i in range(n):
    value = input(f"enter elements {i+1}=")
    items.append(value)
    thistuple = tuple(items)

print("original tuple =", thistuple)

# Remove element
temp = list(thistuple)
remove= input("enter the value you want to remove=")

if remove in temp:
    temp.remove(remove)
    thistuple = tuple(temp)
    print("tuple after removing value =", thistuple)
else:
    print(f"value '{remove}' not found in tuple")