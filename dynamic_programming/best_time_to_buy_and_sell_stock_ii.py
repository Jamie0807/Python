"""
LeetCode 122. 买卖股票的最佳时机 II (Best Time to Buy and Sell Stock II)
难度: 中等

给你一个整数数组 prices ，其中 prices[i] 表示某支股票第 i 天的价格。

在每一天，你可以决定是否购买和/或出售股票。你在任何时候最多只能持有一股股票。
你也可以先购买，然后在 同一天 出售。

返回你能获得的最大利润。

示例 1：
输入：prices = [7,1,5,3,6,4]
输出：7
解释：在第 2 天（股票价格 = 1）的时候买入，在第 3 天（股票价格 = 5）的时候卖出, 这笔交易所能获得利润 = 5 - 1 = 4 。
     随后，在第 4 天（股票价格 = 3）的时候买入，在第 5 天（股票价格 = 6）的时候卖出, 这笔交易所能获得利润 = 6 - 3 = 3 。
     总利润为 4 + 3 = 7 。

示例 2：
输入：prices = [1,2,3,4,5]
输出：4
解释：在第 1 天（股票价格 = 1）的时候买入，在第 5 天 （股票价格 = 5）的时候卖出, 这笔交易所能获得利润 = 5 - 1 = 4 。
     总利润为 4 。

示例 3：
输入：prices = [7,6,4,3,1]
输出：0
解释：在这种情况下, 交易无法获得正利润，所以不参与交易可以获得最大利润，最大利润为 0 。
"""

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        动态规划（状态机 DP）
        时间复杂度: O(n)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass
    
    def maxProfit_greedy(self, prices: List[int]) -> int:
        """
        贪心算法
        时间复杂度: O(n)
        空间复杂度: O(1)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    prices1 = [7, 1, 5, 3, 6, 4]
    print(f"输入: prices = {prices1}")
    print(f"输出: {solution.maxProfit(prices1)}")
    print()
    
    # 测试用例 2
    prices2 = [1, 2, 3, 4, 5]
    print(f"输入: prices = {prices2}")
    print(f"输出: {solution.maxProfit(prices2)}")
    print()
    
    # 测试用例 3
    prices3 = [7, 6, 4, 3, 1]
    print(f"输入: prices = {prices3}")
    print(f"输出: {solution.maxProfit(prices3)}")
