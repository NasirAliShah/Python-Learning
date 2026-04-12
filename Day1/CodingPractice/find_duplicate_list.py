# Find duplicates elements in the list

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5]
duplicate = []

for i in list1:
    if list1.count(i) > 1:
        if i not in duplicate:
            duplicate.append(i)

print(duplicate)

