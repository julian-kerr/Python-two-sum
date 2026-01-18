# Two Sum (Python)

Python solution to the Two Sum problem using a hash map for efficient lookup.

## Problem
Given a list of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`.

## Constraints
- Each input has exactly one valid solution
- The same element cannot be used twice

## Approach
- Store previously seen numbers in a dictionary: `value -> index`
- For each number, check if its complement (`target - num`) is already in the dictionary
- Time complexity: **O(n)**
- Space complexity: **O(n)**

## Run
```bash
python3 two_sum.py
