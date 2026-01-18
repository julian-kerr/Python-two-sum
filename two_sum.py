"""
Two Sum

Given a list of integers and a target value,
return the indices of the two numbers that add up to the target.

Constraints:
- Each input has exactly one valid solution
- The same element cannot be used twice

Approach:
- Use a hash map to store numbers we've already seen
- For each number, check if its complement exists
- This achieves O(n) time complexity
"""

def two_sum(nums, target):
    hashing = {}

    for i, val in enumerate(nums):
        complement = target - val
        if complement in hashing:
            return [hashing[complement], i]
        hashing[val] = i

    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))