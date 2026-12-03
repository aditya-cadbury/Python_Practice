#!/usr/bin/python3

'''
Write a Python program to split a given dictionary of lists into a list of dictionaries.
Original dictionary of lists:
            {'Science': [88, 89, 62, 95], 'Language': [77, 78, 84, 80]}
Split said dictionary of lists into list of dictionaries:
            [{'Science': 88, 'Language': 77}, {'Science': 89, 'Language': 78},
                        {'Science': 62, 'Language': 84},
                        {'Science': 95, 'Language': 80}]
'''

def DofLtoLofD(d1):
    l2 = []
    for k,v in d1.items():


    return l2


# MAIN
d1 = {'Science': [88, 89, 62, 95], 'Language': [77, 78, 84, 80]}
result = DofLtoLofD(d1)

