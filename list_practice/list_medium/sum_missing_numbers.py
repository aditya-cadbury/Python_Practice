#!/usr/bin/python3

# 7. Write a Python program to sum the missing numbers in a given list of integers.
# Sample Data: ([0, 3, 4, 7, 9]) → 22 ([44, 45, 48]) → 93 ([-7, -5, -4, 0]) → -12

def sum_missing_nums(l1):
    first = int(l1[0])
    last = int(l1[len(l1)-1])
    sum = 0
    for i in range(first+1,last):
        if str(i) in l1:
            print(f"i in l1 {i}")
            continue
        else:
            print(f"i NOT ... IN l1 {i}")
            sum = sum + i
    return sum


# MAIN
l1_in = input("Enter Comma seperated values  for your list: ")
l1 = l1_in.split(",")
result = sum_missing_nums(l1)
print(result)




