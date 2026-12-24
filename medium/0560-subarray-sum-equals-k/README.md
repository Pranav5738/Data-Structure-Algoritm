# Subarray Sum Equals K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of integers `nums` and an integer `k`, return *the total number of subarrays whose sum equals to* `k`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

 

Original
Python3
**Example 1:**

```
Input: nums = [1,1,1], k = 2
Output: 2

```

**Example 2:**

```
Input: nums = [1,2,3], k = 3
Output: 2

```

 

**Constraints:**

- 1 <= nums.length <= 2 * 104
- -1000 <= nums[i] <= 1000
- -107 <= k <= 107

## Solution

**Language:** Python  
**Runtime:** 32 ms (beats 65.45%)  
**Memory:** 21.6 MB (beats 90.61%)  
**Submitted:** 2026-12-24T18:12:10.850Z  

```py
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        count = {0: 1}
        prefix_sum = 0
        ans = 0

        for num in nums:

            prefix_sum += num

            if prefix_sum - k in count:
                ans += count[prefix_sum - k]

            count[prefix_sum] = count.get(prefix_sum, 0) + 1

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/subarray-sum-equals-k/)