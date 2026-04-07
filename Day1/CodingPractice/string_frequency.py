# Count frequency in a string


str1 = input("Enter a string to find it's frequence:")

strFreq = {}

for char1 in str1 :
    if char1 in strFreq:
        strFreq[char1] += 1
    else:
        strFreq[char1] = 1
print(strFreq)


str1 = 'abcdabcd'

freq = {}

for char in str1:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

print(freq)

