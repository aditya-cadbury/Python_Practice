#!/usr/bin/python3

# Write a Python program to verify that all values in a dictionary are the same.
# Original Dictionary: {'Cierra Vega': 12, 'Alden Cantrell': 12, 'Kierra Gentry': 12, 'Pierre Cox': 12}
# Check all are 12 in the dictionary: True Check all are 10 in the dictionary: False

def checkAllValueEqual(d1):
    set1 = set(d1.values())
    if len(set1) == 1:
        return True
    else:
        return False


# MAIN
d1= {'Cierra Vega': 12, 'Alden Cantrell': 12, 'Kierra Gentry': 12, 'Pierre Cox': 12}
result = checkAllValueEqual(d1)
print(d1)
print(result)

