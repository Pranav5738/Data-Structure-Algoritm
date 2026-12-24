from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        dq = deque()
        ans = []

        for right in range(len(nums)):

            # Remove elements outside the window
            while dq and dq[0] <= right - k:
                dq.popleft()

            # Remove smaller elements from the back
            while dq and nums[dq[-1]] < nums[right]:
                dq.pop()

            dq.append(right)

            # Window is complete
            if right >= k - 1:
                ans.append(nums[dq[0]])

        return ans