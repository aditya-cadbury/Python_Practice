#!/usr/bin/python3

# Given two Python lists, iterate both lists simultaneously such that list1 displays items in original order and list2 in reverse order.
# It should work for any two lists.
# list1 = [10, 20, 30, 40] list2 = [100, 200, 300, 400] -> Output: 10 400 20 300 30 200 40 100


l1_in = input("Enter Comma Seperated Values for l1 : ")
l2_in = input("Enter Comma Seperated values for l2 : ")
l1 = l1_in.split(",")
l2 = l2_in.split(",")

mixed_list = []

for i in range(len(l1)):
    mixed_list.append(int(l1[i]))
    mixed_list.append(int(l2[-(i+1)]))

print(mixed_list)

