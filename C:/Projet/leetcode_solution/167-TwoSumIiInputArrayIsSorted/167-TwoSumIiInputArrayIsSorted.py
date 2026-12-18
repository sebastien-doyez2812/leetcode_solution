# Last updated: 18/12/2026 11:47:10
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while (left < right):
            current_sum = numbers[right] + numbers[left]
            
            if current_sum == target:
                return [left + 1, right + 1]
            elif current_sum > target:
                right -= 1
            else:
                left += 1
            
        return [0, 0]