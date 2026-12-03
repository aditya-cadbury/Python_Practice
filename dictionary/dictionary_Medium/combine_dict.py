#!/usr/bin/python3

'''
Write a Python program to combine two or more dictionaries, creating a list of values for each key.
Original dictionaries: {'w': 50, 'x': 100, 'y': 'Green', 'z': 400} {'x': 300, 'y': 'Red', 'z': 600} Combined dictionaries,
creating a list of values for each key: {'w': [50], 'x': [100, 300], 'y': ['Green', 'Red'], 'z': [400, 600]}

'''

def combined(d1,d2):
    d3 = {}
    for k,v in d1.items():
        if k not in d3:
            d3[k] = [v]
        else:
            d3[k].append(v)

    for k,v in d2.items():
        if k not in d3:
            d3[k] = [v]
        else:
            d3[k].append(v)

    return d3


# MAIN
d1 = {'w': 50, 'x': 100, 'y': 'Green', 'z': 400}
d2 = {'x': 300, 'y': 'Red', 'z': 600}
result = combined(d1,d2)
print(result)
