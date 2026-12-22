from typing import List


class Solution:
    # 20. Valid Parentheses
    def isValid(self, s: str) -> bool:
        stack = list()
        closeToOpen = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in closeToOpen:
                if len(stack) != 0 and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        if len(stack) != 0:
            return False

        return True

    # 155. Min Stack
    class MinStack:
        def __init__(self):
            self.stack = list()
            self.minimum_stack = list()

        def push(self, val: int) -> None:
            self.stack.append(val)

            # Keep a secondary stack that only has the lowest element seen so far
            if len(self.minimum_stack) == 0:
                self.minimum_stack.append(val)
            else:
                top = self.minimum_stack[-1]
                if val < top:
                    self.minimum_stack.append(val)
                else:
                    self.minimum_stack.append(top)
            return

        def pop(self) -> None:
            self.stack.pop()
            self.minimum_stack.pop()
            return

        def top(self) -> int:
            element = self.stack[-1]
            return element

        def getMin(self) -> int:
            min_element = self.minimum_stack[-1]
            return min_element

    # 150. Evaluate Reverse Polish Notation
    def evalRPN(self, tokens: List[str]) -> int:
        stack = list()
        for token in tokens:
            if token == "+":
                stack.append(stack.pop() + stack.pop())
            elif token == "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif token == "*":
                stack.append(stack.pop() * stack.pop())
            elif token == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(b / a))
            else:
                stack.append(int(token))

        return stack[0]

    # 739. Daily Temperatures
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0] * n
        stack = list()  # (temperature, index)

        for i, temperature in enumerate(temperatures):
            while len(stack) != 0 and temperature > stack[-1][0]:
                _, stack_index = stack.pop()
                result[stack_index] = i - stack_index
            pair = (temperature, i)
            stack.append(pair)

        return result

    # 853. Car Fleet
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = list()

        for p, s in pair:
            time = (target - p) / s
            stack.append(time)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)

    # 84. Largest Rectangle in Histogram
    def largestRectangleArea(self, heights: List[int]) -> int:
        result = 0
        stack = list()  # (i, height)

        for i, h in enumerate(heights):
            start = i
            while len(stack) != 0 and stack[-1][1] > h:
                index, height = stack.pop()
                area = height * (i - index)
                result = max(result, area)
                start = index
            stack.append((start, h))

        n = len(heights)
        for i, h in stack:
            area = h * (n - i)
            result = max(result, area)

        return result
