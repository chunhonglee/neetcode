from typing import List
from collections import deque


class Solution:
    # 121. Best Time to Buy and Sell Stock
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        result = 0
        left = 0

        for right in range(n):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                result = max(result, profit)
            else:
                left = right

        return result

    # 3. Longest Substring Without Repeating Characters
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        result = 0
        seen = set()

        left = 0
        for right in range(n):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            result = max(result, right - left + 1)

        return result

    # 424. Longest Repeating Character Replacement
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        seen = dict()
        result = 0

        # Idea is that we keep track of the frequency of each character
        # The number of replacements = length of the current substring - most frequenct character
        left = 0
        max_frequency = 0
        for right in range(n):
            current = s[right]
            if current in seen:
                seen[current] += 1
            else:
                seen[current] = 1

            max_frequency = max(max_frequency, seen[current])

            while (right - left + 1) - max_frequency > k:
                seen[s[left]] -= 1
                left += 1

            result = max(result, right - left + 1)

        return result

    # 567. Permutation in String
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n_s1 = len(s1)
        n_s2 = len(s2)
        if n_s1 > n_s2:
            return False

        count_s1 = [0] * 26
        count_s2 = [0] * 26

        for i in range(n_s1):
            index_s1 = ord(s1[i]) - ord("a")
            count_s1[index_s1] += 1
            index_s2 = ord(s2[i]) - ord("a")
            count_s2[index_s2] += 1

        if count_s1 == count_s2:
            return True

        left = 0
        for right in range(n_s1, n_s2):
            count_s2[ord(s2[left]) - ord("a")] -= 1
            count_s2[ord(s2[right]) - ord("a")] += 1
            left += 1

            if count_s1 == count_s2:
                return True

        return False

    # 76. Minimum Window Substring
    def minWindow(self, s: str, t: str) -> str:
        n_s = len(s)
        n_t = len(t)
        if n_t == 0:
            return ""

        # Create a count of t
        count_t = dict()
        for c in t:
            count_t[c] = 1 + count_t.get(c, 0)

        seen = dict()
        have, need = 0, len(count_t)
        result = "*" * (n_s + 1)
        left = 0
        for right in range(n_s):
            current = s[right]

            # Update the current seen window and see whether it matches count_t
            seen[current] = 1 + seen.get(current, 0)
            if current in count_t and seen[current] == count_t[current]:
                have += 1

            # If they match we move the left pointer until it doesn't
            while have == need:
                # Check if the length has changed
                length = right - left + 1
                if length < len(result):
                    result = s[left : right + 1]

                # Moving the left pointer and updating the have when needed
                seen[s[left]] -= 1
                if s[left] in count_t and seen[s[left]] < count_t[s[left]]:
                    have -= 1
                left += 1

        if len(result) == (n_s + 1):
            return ""

        return result

    # 239. Sliding Window Maximum
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        result = list()
        queue = deque()  # Index

        left = 0
        for right in range(n):
            # Keep a monotonic increasing queue
            while len(queue) != 0 and nums[right] > nums[queue[-1]]:
                queue.pop()

            queue.append(right)

            length = right - left + 1
            if length == k:
                result.append(nums[queue[0]])

                # If we moved the left pointer and it passed the index of the highest value, remove it
                left += 1
                if left > queue[0]:
                    queue.popleft()

        return result
