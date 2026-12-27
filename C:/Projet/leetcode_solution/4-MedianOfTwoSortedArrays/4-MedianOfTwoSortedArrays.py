# Last updated: 27/12/2026 13:03:59
import numpy as np



class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        low, high = 0, m
        half = (m + n + 1) // 2

        while low <= high:
            i = (low + high) // 2
            j = half - i

            max_left_a = float("-inf") if i == 0 else nums1[i - 1]
            min_right_a = float("inf") if i == m else nums1[i]
            max_left_b = float("-inf") if j == 0 else nums2[j - 1]
            min_right_b = float("inf") if j == n else nums2[j]

            if max_left_a <= min_right_b and max_left_b <= min_right_a:
                if (m + n) % 2 == 1:
                    return float(max(max_left_a, max_left_b))
                return (max(max_left_a, max_left_b) + min(min_right_a, min_right_b)) / 2
            elif max_left_a > min_right_b:
                high = i - 1
            else:
                low = i + 1

        raise ValueError("Input arrays are not sorted.")