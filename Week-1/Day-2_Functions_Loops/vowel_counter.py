# Count vowels in a string

def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for ch in text if ch in vowels)

print(count_vowels("Machine Learning"))