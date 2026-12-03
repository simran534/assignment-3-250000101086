s = input("Enter a string: ")
alphabets = digits = special = 0

for ch in s:
    if ch.isalpha():
        alphabets += 1
    elif ch.isdigit():
        digits += 1
    else:
        special += 1

print(f"Alphabets: {alphabets}, Digits: {digits}, Special Characters: {special}")