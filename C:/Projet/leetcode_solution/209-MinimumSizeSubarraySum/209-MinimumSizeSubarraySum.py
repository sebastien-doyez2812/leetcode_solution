# Last updated: 29/12/2026 11:13:45
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        curr_sum = 0
        min_size = 0

        for right, num in enumerate(nums):
            curr_sum += num
            while curr_sum >= target:
                length = right - left + 1
                if min_size == 0 or length < min_size:
                    min_size = length
                curr_sum -= nums[left]
                left += 1

        return min_size