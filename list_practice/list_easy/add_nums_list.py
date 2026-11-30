#!/usr/bin/python3

# Write a Python program to compute the sum of digits of each number in a given list.

l1_in = input("Enter Comma (,) seperated Values : ")
l1 = l1_in.split(",")

sum = 0

for i in l1:
    if i.isdigit() == True:
        sum = sum + int(i)

print(l1)
print(sum)
