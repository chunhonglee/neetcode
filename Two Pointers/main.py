from typing import List


class Solution:
    # 125. Valid Palindrome
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left <= right:
            while not s[left].isalnum() and left < right:
                left += 1

            while not s[right].isalnum() and left < right:
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

    # 167. Two Sum II - Input Array is Sorted
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            current = numbers[left] + numbers[right]
            if current > target:
                right -= 1
            elif current < target:
                left += 1
            else:
                return [left + 1, right + 1]

        return list()

    # 15. 3Sum
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        for i, current in enumerate(nums):
            # If the current number is positive
            # There is no point continuing, since it is sorted and all the negative numbers are already considered
            if current > 0:
                break

            # We skip the current number, if it is the same as the previous one
            if i > 0 and current == nums[i - 1]:
                continue

            # Assume we keep current fixed, it then boils down to a Two Sum sorted array problem
            left = i + 1
            right = len(nums) - 1
            while left < right:
                total = current + nums[left] + nums[right]
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    result.append([current, nums[left], nums[right]])
                    left += 1
                    # We move the left pointer in case the same number appears multiple times
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1

        return result

    # 11. Container With Most Water
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left = 0
        right = n - 1
        result = 0
        while left < right:
            area = min(heights[left], heights[right]) * (right - left)
            result = max(result, area)
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1

        return result

    # 42. Trapping Rain Water
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0:
            return 0

        result = 0
        left = 0
        right = n - 1
        max_left_height = height[left]
        max_right_height = height[right]
        # The big idea is
        # From the left and right you "shift" the highest base you have seen
        while left < right:
            # Since the left height is lower than the right
            # We know the left side is the bottleneck
            # So we want to shift it to the right
            # Since, we shifted we want to see whether there is water trapped
            if max_left_height < max_right_height:
                left += 1
                # Here we take the max, two cases can happen
                # If the new left position is the new highest
                # There could be no water trapped, since the left side is lower
                # If the new left position is lower
                # Then there could be water trapped, since we know right is higher
                max_left_height = max(max_left_height, height[left])
                result += max_left_height - height[left]
            else:
                right -= 1
                max_right_height = max(max_right_height, height[right])
                result += max_right_height - height[right]

        return result
