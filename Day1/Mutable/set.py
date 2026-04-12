# Mutable - Set
# A set is mutable, which means that you can change its elements.
# Set Methods
# 1. add() - Adds an element to the set
# 2. clear() - Removes all elements from the set
# 3. copy() - Returns a copy of the set
# 4. difference() - Returns a set containing the difference between two or more sets
# 5. difference_update() - Removes the items in this set that are also included in another, specified set
# 6. discard() - Remove the specified item
# 7. intersection() - Returns a set, that is the intersection of two other sets
# 8. intersection_update() - Removes the items in this set that are not present in other, specified set(s)
# 9. isdisjoint() - Returns whether two sets have a intersection or not
# 10. issubset() - Returns whether another set contains this set or not
# 11. issuperset() - Returns whether this set contains another set or not
# 12. pop() - Removes an element from the set
# 13. remove() - Removes the specified element
# 14. symmetric_difference() - Returns a set with the symmetric differences of two sets
# 15. symmetric_difference_update() - inserts the symmetric differences from this set and another
# 16. union() - Return a set containing the union of sets
# 17. update() - Update the set with the union of this set and others

# Set advantages:
# 1. Mutable - You can change its elements.
# 2. Unordered - The elements are in no particular order.
# 3. No duplicates - The set cannot contain duplicate values.
# 4. Set uses hash table for fast lookup.


# Set disadvantages:
# 1. Slow - Sets are slow to access elements by index.
# 2. Memory - Sets use more memory than other data structures.
# 3. Not thread-safe - Sets are not thread-safe.
# 4. Not immutable - Sets are mutable, which means that you can change their elements.

# When and why use sets:
# 1. Tracking unique data
# 2. Data comparison.
# 3. performance optimization.

# Example:
set1 = {1,2,3,4}
set2 = {4,5,6,7}
print(set2.union(set1))
print(set2.difference(set1))
set1.add(8)
print(set1)
set1.clear()
print(set1)
if(not set1):
    print("Set is empty")
