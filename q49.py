t = (1, 2, 3, 4)

# Demonstrating immutability
try:
    t[0] = 99
except TypeError as e:
    print("Immutability error:", e)

# Creating a modified tuple using concatenation (replacing 3 with 30)
modified_t = t[:2] + (30,) + t[3:]
print("Original tuple:", t)
print("Modified tuple:", modified_t)