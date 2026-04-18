thistuple = tuple(map(int, input("Enter numbers: ").split()))
num = int(input("Enter number to find index of: "))

if num in thistuple:
    print("Index of", num, "is:", thistuple.index(num))
else:
    print(num, "is not in the tuple")