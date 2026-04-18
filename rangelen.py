user = input("Enter fruits separated by space: ")


thistuple = tuple(user.split())


for i in range(len(thistuple)):
    print(thistuple[i])