#!/usr/bin/python3

# Write a Python program to remove duplicates from the dictionary.

# d = {'a': 10, 'b': 20, 'c': 10, 'd': 30, 'e': 20}

def dict_remove_duplicates(d1):
    seen = set()
    unique_d = {}

    for k,v in d1.items():
        if v not in seen:
            seen.add(v)
            unique_d[k] = v

    return unique_d


# MAIN
d1 = {'a': 10, 'b': 20, 'c': 10, 'd': 30, 'e': 20}
result = dict_remove_duplicates(d1)
print(d1)
print(result)
