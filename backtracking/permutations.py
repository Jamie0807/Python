"""
LeetCode 46. 全排列 (Permutations)
难度: 中等

给定一个不含重复数字的数组 nums ，返回其所有可能的全排列。你可以按任意顺序返回答案。

示例 1：
输入：nums = [1,2,3]
输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

示例 2：
输入：nums = [0,1]
输出：[[0,1],[1,0]]

示例 3：
输入：nums = [1]
输出：[[1]]
"""

from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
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
    nums1 = [1, 2, 3]
    print(f"输入: nums = {nums1}")
    print(f"输出: {solution.permute(nums1)}")
    print()
    
    # 测试用例 2
    nums2 = [0, 1]
    print(f"输入: nums = {nums2}")
    print(f"输出: {solution.permute(nums2)}")
    print()
    
    # 测试用例 3
    nums3 = [1]
    print(f"输入: nums = {nums3}")
    print(f"输出: {solution.permute(nums3)}")
