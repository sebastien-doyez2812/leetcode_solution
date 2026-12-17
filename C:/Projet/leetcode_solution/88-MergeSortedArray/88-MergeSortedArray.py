# Last updated: 17/12/2026 18:08:29
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        p1 = m - 1          # Dernier élément valide de nums1
        p2 = n - 1          # Dernier élément de nums2
        p = m + n - 1       # Position d'écriture à la fin de nums1

        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[p] = nums1[p1]
                p1 -= 1
            else:
                nums1[p] = nums2[p2]
                p2 -= 1
            p -= 1

        # S'il reste des éléments dans nums2 (cas où ils sont plus petits que tout nums1)
        nums1[:p2 + 1] = nums2[:p2 + 1]