"""
LeetCode 206. 反转链表 (Reverse Linked List)
难度: 简单

给你单链表的头节点 head ，请你反转链表，并返回反转后的链表。

示例 1：
输入：head = [1,2,3,4,5]
输出：[5,4,3,2,1]

示例 2：
输入：head = [1,2]
输出：[2,1]

示例 3：
输入：head = []
输出：[]
"""

from typing import Optional


# 链表节点定义
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        解法一：迭代
        时间复杂度: O(n)
        空间复杂度: O(1)
        """
        # TODO: 实现你的代码
        pass
    
    def reverseList_recursive(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        解法二：递归
        时间复杂度: O(n)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass


# 辅助函数：创建链表
def create_linked_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


# 辅助函数：打印链表
def print_linked_list(head):
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    print(values)


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    head1 = create_linked_list([1, 2, 3, 4, 5])
    print("输入: ", end="")
    print_linked_list(head1)
    result1 = solution.reverseList(head1)
    print("输出: ", end="")
    print_linked_list(result1)
    print()
    
    # 测试用例 2
    head2 = create_linked_list([1, 2])
    print("输入: ", end="")
    print_linked_list(head2)
    result2 = solution.reverseList(head2)
    print("输出: ", end="")
    print_linked_list(result2)
