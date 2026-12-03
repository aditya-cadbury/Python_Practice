#!/usr/bin/python3

'''
Write a Python program to combine values in a list of dictionaries.
Sample data: [{'item': 'item1', 'amount': 400},{'item': 'item2', 'amount': 300}, {'item': 'item1', 'amount': 750}]
Expected Output: Counter({'item1': 1150, 'item2': 300})

'''

def combine_listOfDict(l1):
    d1 = {}

    for i in l1:
        item_name = i['item']
        amount = i['amount']

        if item_name not in d1:
            d1[item_name] = 0

        d1[item_name] += amount

    return d1

# MAIN
l1 = [{'item': 'item1', 'amount': 400},{'item': 'item2', 'amount': 300}, {'item': 'item1', 'amount': 750}]
result = combine_listOfDict(l1)
print(result)

