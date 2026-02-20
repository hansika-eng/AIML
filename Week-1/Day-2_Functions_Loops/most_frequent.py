# Most frequent element

def most_frequent(nums):
    freq = {}

    for n in nums:
        freq[n] = freq.get(n, 0) + 1

    return max(freq, key=freq.get)

print(most_frequent([1, 2, 2, 3, 1, 4, 2]))