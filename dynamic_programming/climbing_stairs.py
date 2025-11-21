"""
LeetCode 70. 爬楼梯 (Climbing Stairs)
难度: 简单

假设你正在爬楼梯。需要 n 阶你才能到达楼顶。

每次你可以爬 1 或 2 个台阶。你有多少种不同的方法可以爬到楼顶呢？

示例 1：
输入：n = 2
输出：2
解释：有两种方法可以爬到楼顶。
1. 1 阶 + 1 阶
2. 2 阶

示例 2：
输入：n = 3
输出：3
解释：有三种方法可以爬到楼顶。
1. 1 阶 + 1 阶 + 1 阶
2. 1 阶 + 2 阶
3. 2 阶 + 1 阶
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        """
        解法一：动态规划
        时间复杂度: O(n)
        空间复杂度: O(1)
        """
        # TODO: 实现你的代码
        pass
    
    def climbStairs_recursive(self, n: int) -> int:
        """
        解法二：递归 + 记忆化
        时间复杂度: O(n)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    n1 = 2
    print(f"输入: n = {n1}")
    print(f"输出: {solution.climbStairs(n1)}")
    print()
    
    # 测试用例 2
    n2 = 3
    print(f"输入: n = {n2}")
    print(f"输出: {solution.climbStairs(n2)}")
    print()
    
    # 测试用例 3
    n3 = 5
    print(f"输入: n = {n3}")
    print(f"输出: {solution.climbStairs(n3)}")
