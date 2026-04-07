# Mutable - List
# A list is mutable, which means that you can change its elements.
# List Methods 

# 1. append() - Adds an element to the end of the list
# 2. extend() - Adds multiple elements to the end of the list
# 3. insert() - Inserts an element at a specific index
# 4. remove() - Removes an element from the list
# 5. pop() - Removes and returns an element from the list
# 6. clear() - Removes all elements from the list
# 7. index() - Returns the index of the first element with the specified value
# 8. count() - Returns the number of elements with the specified value
# 9. sort() - Sorts the list
# 10. reverse() - Reverses the order of the list
# 11. copy() - Returns a copy of the list
# 12. range(start, stop, step) - Returns a sequence of numbers

# List advantages:
# 1. Mutable - You can change its elements.
# 2. Ordered - The elements are in order.
# 3. Allow duplicates - The list can contain duplicate values.
# 4. Changeable - The list can be changed after it is created.
# 5. Heterogeneous - The list can contain different data types.

# list disadvantages:
# 1. Slow - Lists are slow to access elements by index.
# 2. Memory - Lists use more memory than other data structures.
# 3. Not thread-safe - Lists are not thread-safe.
# 4. Not hashable - Lists are not hashable.
# 5. Not immutable - Lists are mutable, which means that you can change their elements.

# When and why use lists:
# 1. When you need a collection of items that can be changed.
# 2. When you need to maintain the order of items.
# 3. When you need to allow duplicate values.
# 4. When you need to change the size of the collection dynamically.
# 5. When you need to store different data types in the same collection.

# Example:
list1 = [10, 2, 30, 4, 5]
# list1[0] = 10
# print(list1[1:4])
print(list1[::-1])
nums = [1, 2, 3, 4, 5]

print(nums[1:4])
print(nums[::-1])
print(list1) # [10, 2, 3, 4, 5]
list1.extend([5,4,61])
print(list1) # [10, 2, 3, 4, 5, 5, 4, 61]
print(list1.index(5))
print(list1.clear())
if(not list1):
    print('List is empty')
else:
    print('List is not empty')