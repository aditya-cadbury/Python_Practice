#!/usr/bin/python3

# Write a Python program to combine two dictionaries by adding values for common keys.
# d1 = {'a': 100, 'b': 200, 'c': 300}
# d2 = {'a': 300, 'b': 200, 'd': 400}
# Sample output: Counter({'a': 400, 'b': 400, 'd': 400, 'c': 300})


def add_ValueforKeys(d1,d2):
    d3 = {}
    for k1,v1 in d1.items():
        for k2,v2 in d2.items():
            if k1 == k2:
                print(f"{k1} and {k2}")
                d3[k1] = v1 + v2
                print(d3)
            elif k2 not in d3:
                print(f"{k2}")
                d3[k2] = v2

        if k1 not in d3:
            d3[k1] = v1
            print(k1)
            print(d3)

    return d3


# MAIN
d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}
result = add_ValueforKeys(d1,d2)
print(result)
