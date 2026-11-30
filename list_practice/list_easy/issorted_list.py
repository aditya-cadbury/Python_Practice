#!/usr/bin/python3

# Write a Python program to check whether a specified list is sorted or not.

l1_in = input("Enter comma (,) seperated values : ")

l1 = l1_in.split(",")

print(l1)
print(l1 == sorted(l1))
