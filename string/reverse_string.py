"""
LeetCode 344. 反转字符串 (Reverse String)
难度: 简单

编写一个函数，其作用是将输入的字符串反转过来。输入字符串以字符数组 s 的形式给出。

不要给另外的数组分配额外的空间，你必须原地修改输入数组、使用 O(1) 的额外空间解决这一问题。

示例 1：
输入：s = ["h","e","l","l","o"]
输出：["o","l","l","e","h"]

示例 2：
输入：s = ["H","a","n","n","a","h"]
输出：["h","a","n","n","a","H"]
"""

from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        双指针（对撞指针）
        时间复杂度: O(n)
        空间复杂度: O(1)
        
        Do not return anything, modify s in-place instead.
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    s1 = ["h", "e", "l", "l", "o"]
    print(f"输入: s = {s1}")
    solution.reverseString(s1)
    print(f"输出: {s1}")
    print()
    
    # 测试用例 2
    s2 = ["H", "a", "n", "n", "a", "h"]
    print(f"输入: s = {s2}")
    solution.reverseString(s2)
    print(f"输出: {s2}")
