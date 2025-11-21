"""
LeetCode 51. N 皇后 (N-Queens)
难度: 困难

按照国际象棋的规则，皇后可以攻击与之处在同一行或同一列或同一斜线上的棋子。

n 皇后问题 研究的是如何将 n 个皇后放置在 n×n 的棋盘上，并且使皇后彼此之间不能相互攻击。

给你一个整数 n ，返回所有不同的 n 皇后问题 的解决方案。

每一种解法包含一个不同的 n 皇后问题 的棋子放置方案，该方案中 'Q' 和 '.' 分别代表了皇后和空位。

示例 1：
输入：n = 4
输出：[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
解释：如上图所示，4 皇后问题存在两个不同的解法。

示例 2：
输入：n = 1
输出：[["Q"]]
"""

from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        """
        回溯算法
        时间复杂度: O(n!)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    n1 = 4
    print(f"输入: n = {n1}")
    result1 = solution.solveNQueens(n1)
    print(f"输出数量: {len(result1)}")
    for i, board in enumerate(result1, 1):
        print(f"\n解法 {i}:")
        for row in board:
            print(row)
    print()
    
    # 测试用例 2
    n2 = 1
    print(f"输入: n = {n2}")
    result2 = solution.solveNQueens(n2)
    print(f"输出: {result2}")
