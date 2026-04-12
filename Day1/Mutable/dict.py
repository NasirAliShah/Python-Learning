# Mutable - Dictionary
# A dictionary is mutable, which means that you can change its elements.

# Dictionary Methods
# 1. clear() - Removes all elements from the dictionary
# 2. copy() - Returns a copy of the dictionary
# 3. fromkeys() - Returns a dictionary with the specified keys and value
# 4. get() - Returns the value of the specified key
# 5. items() - Returns a list containing a tuple for each key value pair
# 6. keys() - Returns a list containing the dictionary's keys
# 7. pop() - Removes the element with the specified key
# 8. popitem() - Removes the last inserted key-value pair
# 9. setdefault() - Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
# 10. update() - Updates the dictionary with the specified key-value pairs
# 11. values() - Returns a list of all the values in the dictionary

# Dictionary advantages:
# 1. Fast - Dictionaries are fast to access elements by key.
# 2. Flexible - Dictionaries are flexible, which means that you can change their elements.
# 3. No duplicates - Dictionaries cannot contain duplicate keys.
# 4. Memory - Dictionaries use more memory than other data structures.

# Dictionary disadvantages:
# 1. Slow - Dictionaries are slow to access elements by index.
# 2. Memory - Dictionaries use more memory than other data structures.
# 3. Not thread-safe - Dictionaries are not thread-safe.
# 4. Not immutable - Dictionaries are mutable, which means that you can change their elements.

# When and why use dictionaries:
# Mapping relationships
# Tracking counts
# Caching/Memoization
# Grouping and aggregating data



# Example:

dict1 = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

print(dict1["name"])    
print(dict1["age"])    
print(dict1["city"])    

print(dict1.get("name") + " is " + str(dict1.get("age")) + " years old and lives in " + dict1.get("city"))

print(dict1.items())
print(dict1.keys())
print(dict1.values())