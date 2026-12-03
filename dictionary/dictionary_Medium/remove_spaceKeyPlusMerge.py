#!/usr/bin/python3

'''
Write a Python program to remove spaces from dictionary keys. After removing spaces, if keys repeat, keep the
latest value.
Ex. i/p: {'S 001': ['Math', 'Science'], 'S 002': ['Math', 'English'], 'S 3': ['Math', 'English'],
'S3': ['English']}
o/p: {'S001': ['Math', 'Science'], 'S002': ['Math', 'English'], 'S3': ['English']}

'''

def temp(d1):
    d2 = {}
    for k,v in  d1.items():
        s1 = ''
        l1 = k.split(" ")
        s1 = "".join(l1)
        d2[s1] = v

    return d2

# MAIN
d1 = {'S 001': ['Math', 'Science'], 'S 002': ['Math', 'English'], 'S 3': ['Math', 'English'], 'S3': ['English']}
result = temp(d1)
print(result)

