\#!/usr/bin/python3

# Write a Python program to calculate the difference between the two lists.

l1 = []
l2 = []

l1_l = int(input("Enter the length of list1 : "))
l2_l = int(input("Enter the length of list2 : "))

for i in range(l1_l):
    n = int(input("Enter the value to enter into l1 : "))
    l1.append(n)

for i in range(l2_l):
    a = int(input("Enter the value to enter into l2: "))
    l2.append(a)


if l1_l > l2_l:
    diff_list = l1_l - l2_l
    print(diff_list)
    for i in range(diff_list):
        l2.append(0)

if l2_l > l1_l:
    diff_list = l2_l - l1_l
    for i in range(diff_list):
        l1.append(0)

print(l1)
print(l2)

diff = 0
for i in range(l1_l):
    diff = diff + abs(l1[i] - l2[i])

print(diff)
