#!/usr/bin/python3

# select only the unique values from this list of dictionaries

def unique_list_value(l1):
    l2 = []
    set1 = set()
    for i in l1:
        if i not in set1:
            l2.append(i)
        else:
            continue

        for k,v in i.items():
            set1.add(k)

    return l2


l1 =  [{"V": "S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"}, {"VII": "S005"}, {"V": "S009"}, {"VIII": "S007"}]
result = unique_list_value(l1)
print(result)
