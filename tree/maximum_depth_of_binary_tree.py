"""
LeetCode 104. 二叉树的最大深度 (Maximum Depth of Binary Tree)
难度: 简单

给定一个二叉树 root ，返回其最大深度。

二叉树的 最大深度 是指从根节点到最远叶子节点的最长路径上的节点数。

示例 1：
输入：root = [3,9,20,null,null,15,7]
输出：3

示例 2：
输入：root = [1,null,2]
输出：2
"""

from typing import Optional


# 二叉树节点定义
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """
        解法一：深度优先搜索 (DFS)
        时间复杂度: O(n)
        空间复杂度: O(height)
        """
        # TODO: 实现你的代码
        pass
    
    def maxDepth_bfs(self, root: Optional[TreeNode]) -> int:
        """
        解法二：广度优先搜索 (BFS)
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
    print(f"输出: {solution.maxDepth(root1)}")
    print()
    
    # 测试用例 2
    root2 = create_tree([1, None, 2])
    print(f"输入: root = [1,null,2]")
    print(f"输出: {solution.maxDepth(root2)}")
