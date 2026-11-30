#!/usr/bin/python3

# 5. Write a Python program to check whether two lists are circularly identical.
# Ex. l1 = [1, 2, 3, 4] l2 = [2, 3, 4, 1] l3 = [4, 1, 2, 3] l4 = [3, 4, 1, 2]
# All l1, l2, l3 and l4 are circularly the same.

def circular_pair(a,b):
    doubled = a + a
    n = len(a)

    for i in range(n):
        if doubled[i:i+n] == b:
            return True
    else:
            return False

def check_circular(l1,l2,l3,l4):
    if len(l1) == len(l2) == len(l3) == len(l4):
        if circular_pair(l1,l2) and circular_pair(l1,l3) and circular_pair(l1,l4):
            return True
        else:
            return False

    else:
        return "Enter Similar sized lists!!!!"

# MAIN
l1_in = input("Enter Comma Seperated Value of list 1 : ")
l2_in = input("Enter Comma Seperated Value of list 2 : ")
l3_in = input("Enter Comma Seperated Value of list 3 : ")
l4_in = input("Enter comma seperated value of list 4 : ")

l1 = l1_in.split(",")
l2 = l2_in.split(",")
l3 = l3_in.split(",")
l4 = l4_in.split(",")

result = check_circular(l1,l2,l3,l4)
print(result)
