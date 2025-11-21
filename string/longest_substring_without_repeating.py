"""
LeetCode 3. 无重复字符的最长子串 (Longest Substring Without Repeating Characters)
难度: 中等

给定一个字符串 s ，请你找出其中不含有重复字符的最长子串的长度。

示例 1:
输入: s = "abcabcbb"
输出: 3 
解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。

示例 2:
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。

示例 3:
输入: s = "pwwkew"
输出: 3
解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。
     请注意，你的答案必须是子串的长度，"pwke" 是一个子序列，不是子串。
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        滑动窗口
        时间复杂度: O(n)
        空间复杂度: O(min(m,n))，m 是字符集大小
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    s1 = "abcabcbb"
    print(f"输入: s = \"{s1}\"")
    print(f"输出: {solution.lengthOfLongestSubstring(s1)}")
    print()
    
    # 测试用例 2
    s2 = "bbbbb"
    print(f"输入: s = \"{s2}\"")
    print(f"输出: {solution.lengthOfLongestSubstring(s2)}")
    print()
    
    # 测试用例 3
    s3 = "pwwkew"
    print(f"输入: s = \"{s3}\"")
    print(f"输出: {solution.lengthOfLongestSubstring(s3)}")
