#!/usr/bin/python3

# Write a Python program to invert a dictionary with unique hashable values.
# Ex. {'Theodore': 10, 'Mathew': 11, 'Roxanne': 9} Sample Output: {10: 'Theodore', 11: 'Mathew', 9: 'Roxanne'}

def invert_dict(d1):
    swap_d1 = {}
    for k,v in d1.items():
        swap_d1[v] = k
    return swap_d1

# MAIN
d1 = {'Theodore': 10, 'Mathew': 11, 'Roxanne': 9}
result = invert_dict(d1)
print(result)



# Method 2 :
# Direct Swapping
'''
dict_swap = dict(zip(d1.values(),d1.keys()))
'''


