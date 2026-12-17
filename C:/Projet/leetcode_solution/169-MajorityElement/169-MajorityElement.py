# Last updated: 17/12/2026 18:12:19
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        res = {}
        for curr_num in nums:
            if curr_num in res:
                res[curr_num] +=1
            else:
                res[curr_num] = 1

        maximum = 0
        key_max = 0
        for key, value in res.items():
            if value > maximum:
                maximum = value
                key_max = key

        return key_max 

        