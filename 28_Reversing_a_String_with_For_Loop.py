# 28. Reversing a String with For Loop
original_str = "Python"
reversed_str = ""

for character in original_str:
    reversed_str = character + reversed_str

print("Original string:", original_str)
print("Reversed string:", reversed_str)
