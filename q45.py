nums = [10, 20, 30]

nums.append(40)              # Adds single element at the end
print("After append(40):", nums)

nums.extend([50, 60])        # Adds multiple elements from an iterable at the end
print("After extend([50, 60]):", nums)

nums.insert(1, 15)           # Inserts 15 at index 1
print("After insert(1, 15):", nums)