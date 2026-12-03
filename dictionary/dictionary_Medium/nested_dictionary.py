#!/usr/bin/python3


'''
Write a Python program to convert more than one list to a nested dictionary.
Original lists: ['S001', 'S002', 'S003', 'S004']
                ['Adina Park', 'Leyton Marsh', 'Duncan Boyle', 'Saim Richards']
                [85, 98, 89, 92]

Nested dictionary: [{'S001': {'Adina Park': 85}}, {'S002': {'Leyton Marsh': 98}},
                   {'S003': {'Duncan Boyle': 89}}, {'S004': {'Saim Richards': 92}}]

'''

def nested_dictionary(l1,l2,l3):
    list_main = []
    for i in range(len(l1)):
        list_main.append({l1[i] : {l2[i] : l3[i]}})

    return list_main



# MAIN
l1 = ['S001', 'S002', 'S003', 'S004']
l2 = ['Adina Park', 'Leyton Marsh', 'Duncan Boyle', 'Saim Richards']
l3 = [85, 98, 89, 92]

result = nested_dictionary(l1,l2,l3)
print(result)
