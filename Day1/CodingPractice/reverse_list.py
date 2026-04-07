# Reverse a list

# There are multiple ways to reverse a list in python
# 1. Using the reverse() method
# 2. Using the slicing method
# 3. Using the reversed() function
# 4. Using a loop

list1 = [1, 2,3,4,5]
list1.reverse()
print(list1)

list2 = [2,4,5,7,8]
list2[::-1]
print(list2)

list3 = [4,5,6,7]
rev = list(reversed(list3))
print(rev)

list4 = [2,3,4,5,6,7,7,8]

i, j=0, len(list4)-1

while i<j:
    list4[i],list4[j]= list4[j], list4[i]
    i = i+1
    j = j-1

print(list4)

