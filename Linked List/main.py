from typing import List, Optional


# Definition for singly-linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Definition for a Node
class Node:
    def __init__(self, x: int, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    # 206. Reverse Linked List
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:
            next = curr.next
            curr.next = prev

            prev = curr
            curr = next

        return prev

    # 21. Merge Two Sorted Lists
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        p1, p2 = list1, list2
        head = node = ListNode()

        while p1 and p2:
            if p1.val < p2.val:
                node.next = p1
                p1 = p1.next
            else:
                node.next = p2
                p2 = p2.next
            node = node.next

        if p1:
            node.next = p1
        else:
            node.next = p2

        return head.next

    # 141. Linked List Cycle
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                return True

        return False

    # 143. Reorder List
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        first_half = head
        second_half = slow.next
        slow.next = None

        prev = None
        while second_half:
            next = second_half.next
            second_half.next = prev
            prev = second_half
            second_half = next

        second_half = prev

        while first_half and second_half:
            first_next = first_half.next
            second_next = second_half.next

            first_half.next = second_half
            second_half.next = first_next

            first_half = first_next
            second_half = second_next

        return

    # 19. Remove Nth Node From End of List
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        while n > 0:
            right = right.next
            n -= 1

        while right:
            left = left.next
            right = right.next

        left.next = left.next.next

        return dummy.next

    # 138. Copy List with Random Pointer
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        if not head:
            return None

        dummy = Node(0, None, None)
        head_node_to_copy = dict()

        p_head = head
        p_copy = dummy
        while p_head:
            # Create a new node
            if p_head in head_node_to_copy:
                new_node = head_node_to_copy[p_head]
            else:
                new_node = Node(p_head.val, None, None)
                head_node_to_copy[p_head] = new_node
            p_copy.next = new_node

            # See where the random pointer points to
            random_node = p_head.random
            if random_node:
                if random_node in head_node_to_copy:
                    new_random_node = head_node_to_copy[random_node]
                else:
                    new_random_node = Node(random_node.val, None, None)
                    head_node_to_copy[random_node] = new_random_node
                new_node.random = new_random_node

            p_head = p_head.next
            p_copy = p_copy.next

        return dummy.next

    # 2. Add Two Numbers
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy

        carry = 0
        h1 = l1
        h2 = l2
        while h1 or h2 or carry:
            v1 = h1.val if h1 else 0
            v2 = h2.val if h2 else 0

            total = v1 + v2 + carry
            carry = total // 10
            remainder = total % 10
            current.next = ListNode(remainder, None)

            current = current.next
            h1 = h1.next if h1 else None
            h2 = h2.next if h2 else None

        return dummy.next

    # 287. Find Duplicate Number
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow

        return -1

    # 146. LRU Cache
    class LRUListNode:
        def __init__(self, key=-1, val=-1):
            self.key = key
            self.val = val
            self.prev = None
            self.next = None

    class LRUCache:
        def __init__(self, capacity: int):
            self.index = dict()
            self.capacity = capacity

            self.head = LRUListNode(-1, -1)
            self.tail = LRUListNode(-1, -1)
            self.head.next = self.tail
            self.tail.prev = self.head

        def get(self, key: int) -> int:
            if key in self.index:
                current = self.index[key]
                self.remove(current)
                self.insert(current)

                return current.val

            return -1

        def put(self, key: int, value: int) -> None:
            if key in self.index:
                current = self.index[key]
                current.val = value
                self.remove(current)
                self.insert(current)

                return

            new_node = LRUListNode(key, value)
            self.index[key] = new_node
            self.insert(new_node)

            if len(self.index) > self.capacity:
                self.index.pop(self.head.next.key)
                self.head = self.head.next

            return

        # Removes the node from the list
        def remove(self, node: LRUListNode) -> None:
            prev = node.prev
            next = node.next

            prev.next = next
            next.prev = prev

            return

        # Inserts the node at the front (tail)
        def insert(self, node: LRUListNode) -> None:
            tail_prev = self.tail.prev
            tail_prev.next = node
            node.prev = tail_prev

            node.next = self.tail
            self.tail.prev = node

            return

    # 23. Merge k Sorted Lists
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None

        while len(lists) > 1:
            merged_lists = []

            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                merged_list = self.mergeList(l1, l2)
                merged_lists.append(merged_list)
            lists = merged_lists
        return lists[0]

    def mergeList(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        current = dummy

        while l1 and l2:
            if l1.val < l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next

        if l1:
            current.next = l1
        else:
            current.next = l2

        return dummy.next
