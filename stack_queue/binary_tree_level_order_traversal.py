"""
LeetCode 102. 二叉树的层序遍历 (Binary Tree Level Order Traversal)
难度: 中等

给你二叉树的根节点 root ，返回其节点值的 层序遍历 。 
（即逐层地，从左到右访问所有节点）。

示例 1：
输入：root = [3,9,20,null,null,15,7]
输出：[[3],[9,20],[15,7]]

示例 2：
输入：root = [1]
输出：[[1]]

示例 3：
输入：root = []
输出：[]
"""

from typing import Optional, List


# 二叉树节点定义
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        BFS（广度优先搜索）+ 队列
        时间复杂度: O(n)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass


# 辅助函数：创建二叉树
def create_tree(values):
    """从列表创建二叉树（层序遍历）"""
    if not values:
        return None
    
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    
    return root


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    root1 = create_tree([3, 9, 20, None, None, 15, 7])
    print(f"输入: root = [3,9,20,null,null,15,7]")
    print(f"输出: {solution.levelOrder(root1)}")
    print()
    
    # 测试用例 2
    root2 = create_tree([1])
    print(f"输入: root = [1]")
    print(f"输出: {solution.levelOrder(root2)}")
    print()
    
    # 测试用例 3
    root3 = create_tree([])
    print(f"输入: root = []")
    print(f"输出: {solution.levelOrder(root3)}")
