nums1 = [-4, -3, -2, 1, 4]
nums2 = [-4, -3, -2, 1, 2, 3, 4]

def find_pairs(nums):
    positives = set()
    negatives = set()

    for n in nums:
        if n > 0:
            positives.add(n)
        elif n < 0:
            negatives.add(-n)  # store magnitude

    result = []
    for p in positives:
        if p in negatives:
            result.append(p)

    return sorted(result, reverse=True)
print(find_pairs(nums1))
print(find_pairs(nums2))

