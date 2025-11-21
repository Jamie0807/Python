"""
LeetCode 78. 子集 (Subsets)
难度: 中等

给你一个整数数组 nums ，数组中的元素 互不相同 。返回该数组所有可能的子集（幂集）。

解集 不能 包含重复的子集。你可以按 任意顺序 返回解集。

示例 1：
输入：nums = [1,2,3]
输出：[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

示例 2：
输入：nums = [0]
输出：[[],[0]]
"""

from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        回溯算法
        时间复杂度: O(2^n)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 3]
    print(f"输入: nums = {nums1}")
    print(f"输出: {solution.subsets(nums1)}")
    print()
    
    # 测试用例 2
    nums2 = [0]
    print(f"输入: nums = {nums2}")
    print(f"输出: {solution.subsets(nums2)}")
