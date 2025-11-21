"""
LeetCode 141. 环形链表 (Linked List Cycle)
难度: 简单

给你一个链表的头节点 head ，判断链表中是否有环。

如果链表中有某个节点，可以通过连续跟踪 next 指针再次到达，则链表中存在环。
如果链表中存在环，则返回 true 。 否则，返回 false 。

示例 1：
输入：head = [3,2,0,-4], pos = 1
输出：true
解释：链表中有一个环，其尾部连接到第二个节点。

示例 2：
输入：head = [1,2], pos = 0
输出：true
解释：链表中有一个环，其尾部连接到第一个节点。

示例 3：
输入：head = [1], pos = -1
输出：false
解释：链表中没有环。
"""

from typing import Optional


# 链表节点定义
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        快慢指针（Floyd 判圈算法）
        时间复杂度: O(n)
        空间复杂度: O(1)
        """
        # TODO: 实现你的代码
        pass


# 辅助函数：创建带环的链表
def create_cycle_linked_list(values, pos):
    """
    创建带环的链表
    pos: 环的入口位置，-1 表示无环
    """
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    cycle_entry = None
    
    if pos == 0:
        cycle_entry = head
    
    for i, val in enumerate(values[1:], 1):
        current.next = ListNode(val)
        current = current.next
        if i == pos:
            cycle_entry = current
    
    # 创建环
    if pos != -1:
        current.next = cycle_entry
    
    return head


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1：有环
    head1 = create_cycle_linked_list([3, 2, 0, -4], 1)
    print(f"输入: head = [3,2,0,-4], pos = 1")
    print(f"输出: {solution.hasCycle(head1)}")
    print()
    
    # 测试用例 2：有环
    head2 = create_cycle_linked_list([1, 2], 0)
    print(f"输入: head = [1,2], pos = 0")
    print(f"输出: {solution.hasCycle(head2)}")
    print()
    
    # 测试用例 3：无环
    head3 = create_cycle_linked_list([1], -1)
    print(f"输入: head = [1], pos = -1")
    print(f"输出: {solution.hasCycle(head3)}")
