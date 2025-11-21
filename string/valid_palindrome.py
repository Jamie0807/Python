"""
LeetCode 125. 验证回文串 (Valid Palindrome)
难度: 简单

如果在将所有大写字符转换为小写字符、并移除所有非字母数字字符之后，短语正着读和反着读都一样。
则可以认为该短语是一个回文串。

字母和数字都属于字母数字字符。

给你一个字符串 s，如果它是回文串，返回 true ；否则，返回 false 。

示例 1：
输入: s = "A man, a plan, a canal: Panama"
输出：true
解释："amanaplanacanalpanama" 是回文串。

示例 2：
输入：s = "race a car"
输出：false
解释："raceacar" 不是回文串。

示例 3：
输入：s = " "
输出：true
解释：在移除非字母数字字符之后，s 是一个空字符串 "" 。
由于空字符串正着反着读都一样，所以是回文串。
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        双指针法
        时间复杂度: O(n)
        空间复杂度: O(1)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    s1 = "A man, a plan, a canal: Panama"
    print(f"输入: s = \"{s1}\"")
    print(f"输出: {solution.isPalindrome(s1)}")
    print()
    
    # 测试用例 2
    s2 = "race a car"
    print(f"输入: s = \"{s2}\"")
    print(f"输出: {solution.isPalindrome(s2)}")
    print()
    
    # 测试用例 3
    s3 = " "
    print(f"输入: s = \"{s3}\"")
    print(f"输出: {solution.isPalindrome(s3)}")
