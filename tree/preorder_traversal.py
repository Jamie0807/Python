"""
LeetCode 144. 二叉树的前序遍历 (Binary Tree Preorder Traversal)
难度: 简单

给你二叉树的根节点 root ，返回它节点值的 前序 遍历。

前序遍历顺序：根节点 -> 左子树 -> 右子树

示例 1：
输入：root = [1,null,2,3]
输出：[1,2,3]

示例 2：
输入：root = []
输出：[]

示例 3：
输入：root = [1]
输出：[1]
"""

from typing import Optional, List


# 二叉树节点定义
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        """
        DFS - 递归
        时间复杂度: O(n)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass
    
    def preorderTraversal_iterative(self, root: Optional[TreeNode]) -> List[int]:
        """
        DFS - 迭代（使用栈）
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
    root1 = create_tree([1, None, 2, 3])
    print(f"输入: root = [1,null,2,3]")
    print(f"输出: {solution.preorderTraversal(root1)}")
    print()
    
    # 测试用例 2
    root2 = create_tree([])
    print(f"输入: root = []")
    print(f"输出: {solution.preorderTraversal(root2)}")
    print()
    
    # 测试用例 3
    root3 = create_tree([1])
    print(f"输入: root = [1]")
    print(f"输出: {solution.preorderTraversal(root3)}")
