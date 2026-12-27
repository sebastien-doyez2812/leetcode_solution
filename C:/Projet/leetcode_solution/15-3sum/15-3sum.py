# Last updated: 27/12/2026 11:19:26
class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        triplet = []
        nums.sort()
        old_val = None

        for idx in range(len(nums)):
            if old_val is not None and nums[idx] == old_val:
                print("continue")
                continue

            ptr1 = idx + 1
            ptr2 = len(nums) - 1

            while ptr1 < ptr2:
                if nums[idx] + nums[ptr1] < -nums[ptr2]:
                    ptr1 += 1
                elif nums[idx] + nums[ptr1] > -nums[ptr2]:
                    ptr2 -= 1
                else:
                    triplet.append([nums[idx], nums[ptr1], nums[ptr2]])

                    while ptr1 < ptr2 and nums[ptr1] == nums[ptr1 + 1]:
                        ptr1 += 1
                    while ptr1 < ptr2 and nums[ptr2] == nums[ptr2 - 1]:
                        ptr2 -= 1

                    ptr1 += 1
                    ptr2 -= 1

            old_val = nums[idx]

        return triplet
