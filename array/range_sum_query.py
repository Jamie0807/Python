"""
前缀和 - 区间和查询示例
难度: 简单

给定一个整数数组 nums 和多个查询 queries，每个查询包含两个索引 [left, right]。
对于每个查询，计算 nums[left] 到 nums[right] 的和（包括左右端点）。

示例：
输入：nums = [1, 2, 3, 4, 5], queries = [[0, 2], [1, 4], [0, 4]]
输出：[6, 14, 15]
解释：
  查询 1: nums[0] + nums[1] + nums[2] = 1 + 2 + 3 = 6
  查询 2: nums[1] + nums[2] + nums[3] + nums[4] = 2 + 3 + 4 + 5 = 14
  查询 3: nums[0] + nums[1] + nums[2] + nums[3] + nums[4] = 15
"""

from typing import List


class Solution:
    def rangeSum(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        """
        前缀和
        时间复杂度: O(n + q)，n 是数组长度，q 是查询次数
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 3, 4, 5]
    queries1 = [[0, 2], [1, 4], [0, 4]]
    print(f"输入: nums = {nums1}, queries = {queries1}")
    print(f"输出: {solution.rangeSum(nums1, queries1)}")
    print()
    
    # 测试用例 2
    nums2 = [-2, 0, 3, -5, 2, -1]
    queries2 = [[0, 2], [2, 5], [0, 5]]
    print(f"输入: nums = {nums2}, queries = {queries2}")
    print(f"输出: {solution.rangeSum(nums2, queries2)}")
