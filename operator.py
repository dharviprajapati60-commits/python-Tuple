user = input("Enter fruits separated by space: ")
fruits = tuple(user.split())
n = int(input("Enter how many times to repeat: "))
thistuple = fruits * n

print("Result:", thistuple)