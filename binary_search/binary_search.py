"""
LeetCode 704. 二分查找 (Binary Search)
难度: 简单

给定一个 n 个元素有序的（升序）整型数组 nums 和一个目标值 target  ，
写一个函数搜索 nums 中的 target，如果目标值存在返回下标，否则返回 -1。

示例 1:
输入: nums = [-1,0,3,5,9,12], target = 9
输出: 4
解释: 9 出现在 nums 中并且下标为 4

示例 2:
输入: nums = [-1,0,3,5,9,12], target = 2
输出: -1
解释: 2 不存在 nums 中因此返回 -1
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        二分查找
        时间复杂度: O(log n)
        空间复杂度: O(1)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    nums1 = [-1, 0, 3, 5, 9, 12]
    target1 = 9
    print(f"输入: nums = {nums1}, target = {target1}")
    print(f"输出: {solution.search(nums1, target1)}")
    print()
    
    # 测试用例 2
    nums2 = [-1, 0, 3, 5, 9, 12]
    target2 = 2
    print(f"输入: nums = {nums2}, target = {target2}")
    print(f"输出: {solution.search(nums2, target2)}")
