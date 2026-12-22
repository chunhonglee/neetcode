from typing import List


class Solution:
    # 217. Contains Duplicate
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = dict()
        for num in nums:
            if num in seen:
                return True
            seen[num] = True

        return False

    # 242. Valid Anagram
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = [0] * 26
        n = len(s)
        for i in range(n):
            count[ord(s[i]) - ord("a")] += 1
            count[ord(t[i]) - ord("a")] -= 1

        for v in count:
            if v != 0:
                return False

        return True

    # 1. Two Sum
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()
        for i, num in enumerate(nums):
            want = target - num
            if want in seen:
                return [seen[want], i]

            seen[num] = i

        return list()

    # 49. Group Anagrams
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()
        for s in strs:
            frequencies = [0] * 26
            for c in s:
                index = ord(c) - ord("a")
                frequencies[index] += 1

            key = tuple(frequencies)
            if key in anagrams:
                anagrams[key].append(s)
            else:
                anagrams[key] = [s]

        result = list(anagrams.values())
        return result

    # 347. Top K Frequent Elements
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        n = len(nums)
        frequencies = [[] for _ in range(n + 1)]
        for key, value in count.items():
            frequencies[value].append(key)

        result = []
        for i in range(n, 0, -1):
            for num in frequencies[i]:
                result.append(num)
                if len(result) == k:
                    return result

        return list()

    # 271. Encode and Decode Strings
    def encode(self, strs: List[str]) -> str:
        string_builder = []
        for s in strs:
            n = str(len(s))
            string_builder.append(n)
            string_builder.append("#")
            string_builder.append(s)

        encoded_string = "".join(string_builder)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        i = 0
        n = len(s)
        result = []

        while i < n:
            current = i
            while s[current] != "#":
                current += 1
            length = int(s[i:current])

            i = current + 1
            current = i + length
            string = s[i:current]
            result.append(string)

            i = current

        return result

    # 238. Product of Array Except Self
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_pass = [1] * n
        for i in range(1, n):
            prefix_pass[i] = prefix_pass[i - 1] * nums[i - 1]

        suffix_pass = [1] * n
        for i in range(n - 2, -1, -1):
            suffix_pass[i] = suffix_pass[i + 1] * nums[i + 1]

        result = [0] * n
        for i in range(n):
            result[i] = prefix_pass[i] * suffix_pass[i]

        return result

    # 36. Valid Sudoku
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        rows_seen = [set() for _ in range(9)]
        cols_seen = [set() for _ in range(9)]

        for row in range(n):
            for col in range(n):
                current = board[row][col]
                if current == ".":
                    continue

                # Check row
                if current in rows_seen[row]:
                    return False
                else:
                    rows_seen[row].add(current)

                # Check column
                if current in cols_seen[col]:
                    return False
                else:
                    cols_seen[col].add(current)

        # Check 3x3 boxes
        for row in range(0, n, 3):
            for col in range(0, n, 3):
                if not self.validBox(board, row, col):
                    return False

        return True

    def validBox(self, board: List[List[str]], row: int, col: int) -> bool:
        seen = set()
        for i in range(row, row + 3):
            for j in range(col, col + 3):
                current = board[i][j]
                if current == ".":
                    continue

                if current in seen:
                    return False
                else:
                    seen.add(current)

        return True

    # 128. Longest Consecutive Sequence
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)

        result = 0
        for start in seen:
            # Check whether the number is the start of a sequence
            previous = start - 1
            if previous not in seen:
                longest = 1
                next_num = start + 1
                # If it is the start, try to see how far it goes
                while next_num in seen:
                    longest += 1
                    next_num += 1

                if longest > result:
                    result = longest

        return result
