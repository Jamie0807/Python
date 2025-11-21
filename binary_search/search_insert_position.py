"""
LeetCode 35. 搜索插入位置 (Search Insert Position)
难度: 简单

给定一个排序数组和一个目标值，在数组中找到目标值，并返回其索引。
如果目标值不存在于数组中，返回它将会被按顺序插入的位置。

请必须使用时间复杂度为 O(log n) 的算法。

示例 1:
输入: nums = [1,3,5,6], target = 5
输出: 2

示例 2:
输入: nums = [1,3,5,6], target = 2
输出: 1

示例 3:
输入: nums = [1,3,5,6], target = 7
输出: 4
"""

from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        """
        二分查找（查找左边界）
        时间复杂度: O(log n)
        空间复杂度: O(1)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 3, 5, 6]
    target1 = 5
    print(f"输入: nums = {nums1}, target = {target1}")
    print(f"输出: {solution.searchInsert(nums1, target1)}")
    print()
    
    # 测试用例 2
    nums2 = [1, 3, 5, 6]
    target2 = 2
    print(f"输入: nums = {nums2}, target = {target2}")
    print(f"输出: {solution.searchInsert(nums2, target2)}")
    print()
    
    # 测试用例 3
    nums3 = [1, 3, 5, 6]
    target3 = 7
    print(f"输入: nums = {nums3}, target = {target3}")
    print(f"输出: {solution.searchInsert(nums3, target3)}")
