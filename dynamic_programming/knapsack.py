"""
0-1 背包问题 (0-1 Knapsack Problem)
难度: 中等

给定 n 个物品，每个物品有重量 weights[i] 和价值 values[i]。
给定一个容量为 capacity 的背包，每个物品只能选择一次（要么选，要么不选），
求背包能装下的物品的最大总价值。

示例 1：
输入：weights = [1, 3, 4], values = [15, 20, 30], capacity = 4
输出：35
解释：选择物品 0 和物品 1，总重量 = 1 + 3 = 4，总价值 = 15 + 20 = 35

示例 2：
输入：weights = [2, 3, 4, 5], values = [3, 4, 5, 6], capacity = 5
输出：7
解释：选择物品 0 和物品 1，总重量 = 2 + 3 = 5，总价值 = 3 + 4 = 7
"""

from typing import List


class Solution:
    def knapsack(self, weights: List[int], values: List[int], capacity: int) -> int:
        """
        动态规划（二维 DP）
        时间复杂度: O(n * capacity)
        空间复杂度: O(n * capacity)
        """
        # TODO: 实现你的代码
        pass
    
    def knapsack_optimized(self, weights: List[int], values: List[int], capacity: int) -> int:
        """
        动态规划（一维 DP，空间优化）
        时间复杂度: O(n * capacity)
        空间复杂度: O(capacity)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    weights1 = [1, 3, 4]
    values1 = [15, 20, 30]
    capacity1 = 4
    print(f"输入: weights = {weights1}, values = {values1}, capacity = {capacity1}")
    print(f"输出: {solution.knapsack(weights1, values1, capacity1)}")
    print()
    
    # 测试用例 2
    weights2 = [2, 3, 4, 5]
    values2 = [3, 4, 5, 6]
    capacity2 = 5
    print(f"输入: weights = {weights2}, values = {values2}, capacity = {capacity2}")
    print(f"输出: {solution.knapsack(weights2, values2, capacity2)}")
