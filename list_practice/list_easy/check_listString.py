#!/usr/bin/python3

# Write a Python program to count the number of strings from a given list of strings.
# The condition is that the string length is 2 or more and the first and last characters are the same.
# Sample List: ['abc', 'xyz', 'aba', '1221'] Expected Result: 2


l1_l = input("Enter the comma seperated values : ")
l1 = l1_l.split(",")

result = []

for i in l1:
    if i.isdigit() == False:
        if len(i) > 2:
            if i[0] == i[len(i)-1]:
                result.append(i)
    else:
        continue
print(l1)
print(result)
print(len(result))
