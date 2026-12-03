fruits = ["apple", "banana", "cherry", "mango", "banana"]
item = input("Enter element to find index of: ")

if item in fruits:
    print(f"First index of '{item}':", fruits.index(item))
else:
    print(f"'{item}' is not in the list.")