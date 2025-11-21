"""
LeetCode 203. 移除链表元素 (Remove Linked List Elements)
难度: 简单

给你一个链表的头节点 head 和一个整数 val ，请你删除链表中所有满足 Node.val == val 的节点，
并返回新的头节点。

示例 1：
输入：head = [1,2,6,3,4,5,6], val = 6
输出：[1,2,3,4,5]

示例 2：
输入：head = [], val = 1
输出：[]

示例 3：
输入：head = [7,7,7,7], val = 7
输出：[]
"""

from typing import Optional


# 链表节点定义
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        """
        虚拟头节点
        时间复杂度: O(n)
        空间复杂度: O(1)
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
    head1 = create_linked_list([1, 2, 6, 3, 4, 5, 6])
    val1 = 6
    print(f"输入: head = [1,2,6,3,4,5,6], val = {val1}")
    result1 = solution.removeElements(head1, val1)
    print("输出: ", end="")
    print_linked_list(result1)
    print()
    
    # 测试用例 2
    head2 = create_linked_list([])
    val2 = 1
    print(f"输入: head = [], val = {val2}")
    result2 = solution.removeElements(head2, val2)
    print("输出: ", end="")
    print_linked_list(result2)
    print()
    
    # 测试用例 3
    head3 = create_linked_list([7, 7, 7, 7])
    val3 = 7
    print(f"输入: head = [7,7,7,7], val = {val3}")
    result3 = solution.removeElements(head3, val3)
    print("输出: ", end="")
    print_linked_list(result3)
