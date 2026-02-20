# Data normalization (ML preprocessing)

def normalize(nums):
    mn, mx = min(nums), max(nums)
    return [(x - mn) / (mx - mn) for x in nums]

print(normalize([10, 20, 30]))