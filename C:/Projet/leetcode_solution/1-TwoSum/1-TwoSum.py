# Last updated: 27/12/2026 11:19:33
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        indexed = [(value, idx) for idx, value in enumerate(nums)]
        indexed.sort()

        left, right = 0, len(indexed) - 1
        while left < right:
            current_sum = indexed[left][0] + indexed[right][0]
            if current_sum == target:
                return [indexed[left][1], indexed[right][1]]
            elif current_sum > target:
                right -= 1
            else:
                left += 1
