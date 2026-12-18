# Last updated: 17/12/2026 21:37:05
from collections import deque


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums)
        file = deque(nums)
        for idx in range(k):
            file.appendleft(file.pop())
        
        nums[:] = list(file)
        
