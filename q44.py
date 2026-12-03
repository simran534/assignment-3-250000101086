original = [1, 2, 3, 4]

# Direct assignment (creates a reference to the same list)
alias = original
alias.append(5)

# Shallow copy (creates a new independent list)
copied = original.copy()
copied.append(6)

print("Original list:", original)
print("Direct assignment list:", alias)
print("Copied list:", copied)