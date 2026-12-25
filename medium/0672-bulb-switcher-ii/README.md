# Bulb Switcher II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

There is a room with `n` bulbs labeled from `1` to `n` that all are turned on initially, and **four buttons** on the wall. Each of the four buttons has a different functionality where:

- Button 1: Flips the status of all the bulbs.
- Button 2: Flips the status of all the bulbs with even labels (i.e., 2, 4, ...).
- Button 3: Flips the status of all the bulbs with odd labels (i.e., 1, 3, ...).
- Button 4: Flips the status of all the bulbs with a label j = 3k + 1 where k = 0, 1, 2, ... (i.e., 1, 4, 7, 10, ...).

You must make **exactly** `presses` button presses in total. For each press, you may pick **any** of the four buttons to press.

Given the two integers `n` and `presses`, return *the number of **different possible statuses** after performing all *`presses`* button presses*.

 

Original
Python3
**Example 1:**

```
Input: n = 1, presses = 1
Output: 2
Explanation: Status can be:
- [off] by pressing button 1
- [on] by pressing button 2

```

**Example 2:**

```
Input: n = 2, presses = 1
Output: 3
Explanation: Status can be:
- [off, off] by pressing button 1
- [on, off] by pressing button 2
- [off, on] by pressing button 3

```

**Example 3:**

```
Input: n = 3, presses = 1
Output: 4
Explanation: Status can be:
- [off, off, off] by pressing button 1
- [on, off, on] by pressing button 2
- [off, on, off] by pressing button 3
- [off, on, on] by pressing button 4

```

 

**Constraints:**

- 1 <= n <= 1000
- 0 <= presses <= 1000

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 16.44%)  
**Memory:** 19.4 MB (beats 12.89%)  
**Submitted:** 2026-12-25T16:57:57.341Z  

```py
class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        bulbs = min(n, 6)
        seen = set()

        for mask in range(16):

            # Count switches pressed an odd number of times
            bits = bin(mask).count('1')

            if bits > presses:
                continue

            # Remaining presses must be even
            if (presses - bits) % 2 != 0:
                continue

            state = []

            for i in range(bulbs):

                light = 1

                # Switch 1: Flip all
                if mask & 1:
                    light ^= 1

                # Switch 2: Flip even positions
                if mask & 2 and (i + 1) % 2 == 0:
                    light ^= 1

                # Switch 3: Flip odd positions
                if mask & 4 and (i + 1) % 2 == 1:
                    light ^= 1

                # Switch 4: Flip positions 1, 4, 7...
                if mask & 8 and (i + 1) % 3 == 1:
                    light ^= 1

                state.append(light)

            seen.add(tuple(state))

        return len(seen)
```

---

[View on LeetCode](https://leetcode.com/problems/bulb-switcher-ii/)