#!/usr/bin/python3

import math

'''
Write a Python program to group the elements of a given list based on the given function. Original list & function: [7, 23, 3.2, 3.3, 8.4],
Function name: floor Output: {7: [7], 23: [23], 3: [3.2, 3.3], 8: [8.4]} Original list & function: ['Red', 'Green', 'Black', 'White', 'Pink'],
Function name: len Output: {3: ['Red'], 5: ['Green', 'Black', 'White'], 4: ['Pink']}

'''

def floor(l1):
    d1 = {}
    for i in l1:
        key = math.floor(i)
        if key not in d1:
            d1[key] = [i]
        else:
            d1[key].append(i)
    return d1

def length(l2):
    d2 = {}
    for i in l2:
        key = len(i)
        if key not in d2:
            d2[key] = [i]
        else:
            d2[key].append(i)

    return d2



# MAIN
l1 = [7, 23, 3.2, 3.3, 8.4]
l2 = ['Red', 'Green', 'Black', 'White', 'Pink']
result1 = floor(l1)
result2 = length(l2)

print(result1)
print(result2)
