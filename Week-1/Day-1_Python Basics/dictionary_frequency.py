# Frequency Counter using Dictionary
nums = [1, 2, 2, 3, 1, 4, 2]
count = {}
for n in nums:
    count[n] = count.get(n, 0) + 1
print("Frequency:", count)