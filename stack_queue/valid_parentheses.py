"""
LeetCode 20. 有效的括号 (Valid Parentheses)
难度: 简单

给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s ，判断字符串是否有效。

有效字符串需满足：
1. 左括号必须用相同类型的右括号闭合。
2. 左括号必须以正确的顺序闭合。
3. 每个右括号都有一个对应的相同类型的左括号。

示例 1：
输入：s = "()"
输出：true

示例 2：
输入：s = "()[]{}"
输出：true

示例 3：
输入：s = "(]"
输出：false

示例 4：
输入：s = "([)]"
输出：false
"""


class Solution:
    def isValid(self, s: str) -> bool:
        """
        栈
        时间复杂度: O(n)
        空间复杂度: O(n)
        """
        # TODO: 实现你的代码
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    
    # 测试用例 1
    s1 = "()"
    print(f"输入: s = \"{s1}\"")
    print(f"输出: {solution.isValid(s1)}")
    print()
    
    # 测试用例 2
    s2 = "()[]{}"
    print(f"输入: s = \"{s2}\"")
    print(f"输出: {solution.isValid(s2)}")
    print()
    
    # 测试用例 3
    s3 = "(]"
    print(f"输入: s = \"{s3}\"")
    print(f"输出: {solution.isValid(s3)}")
    print()
    
    # 测试用例 4
    s4 = "([)]"
    print(f"输入: s = \"{s4}\"")
    print(f"输出: {solution.isValid(s4)}")
