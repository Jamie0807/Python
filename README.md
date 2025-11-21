# LeetCode 练习项目

这是一个用于练习 LeetCode 面试题的 Python 项目。

## 项目结构

```
Python/
├── array/                    # 数组相关题目
│   ├── __init__.py
│   ├── two_sum.py
│   └── best_time_to_buy_and_sell_stock.py
├── string/                   # 字符串相关题目
│   ├── __init__.py
│   └── valid_palindrome.py
├── linked_list/              # 链表相关题目
│   ├── __init__.py
│   └── reverse_linked_list.py
├── tree/                     # 树相关题目
│   ├── __init__.py
│   └── maximum_depth_of_binary_tree.py
├── dynamic_programming/      # 动态规划相关题目
│   ├── __init__.py
│   └── climbing_stairs.py
├── utils/                    # 工具函数
│   ├── __init__.py
│   └── test_helper.py
├── 时间复杂度和空间复杂度详解.md  # Big O 复杂度教程
├── 常见算法分类详解.md            # 10 种算法分类完整指南
├── README.md
├── .gitignore
└── __init__.py
```

## 已包含的题目

### 数组 (Array)
- **1. 两数之和** (Two Sum) - 简单
- **121. 买卖股票的最佳时机** (Best Time to Buy and Sell Stock) - 简单

### 字符串 (String)
- **125. 验证回文串** (Valid Palindrome) - 简单

### 链表 (Linked List)
- **206. 反转链表** (Reverse Linked List) - 简单

### 树 (Tree)
- **104. 二叉树的最大深度** (Maximum Depth of Binary Tree) - 简单

### 动态规划 (Dynamic Programming)
- **70. 爬楼梯** (Climbing Stairs) - 简单

## 使用方法

### 1. 运行单个题目

直接运行题目文件，会执行内置的测试用例：

```bash
python array/two_sum.py
```

### 2. 实现题目

每个题目文件都包含：
- 题目描述和示例
- 预定义的解法方法（待实现）
- 测试用例

你只需要在 `TODO: 实现你的代码` 处填写你的解决方案即可。

### 3. 添加新题目

你可以参考现有文件的格式，在对应分类的文件夹中添加新题目：

```python
"""
LeetCode [题号]. [题目名称]
难度: [简单/中等/困难]

[题目描述]

示例：
输入：...
输出：...
解释：...
"""

class Solution:
    def methodName(self, params):
        # TODO: 实现你的代码
        pass

# 测试用例
if __name__ == "__main__":
    solution = Solution()
    # 添加测试用例
```

## 学习建议

1. **循序渐进**：从简单题目开始，逐步挑战更难的题目
2. **多种解法**：尝试用不同方法解决同一题目
3. **理解复杂度**：注意时间复杂度和空间复杂度
4. **及时总结**：解决问题后总结规律和技巧
5. **定期复习**：定期回顾已做过的题目

## 常见算法分类

详细内容请查看 **常见算法分类详解.md**

| 分类 | 核心技巧 | 典型题目 |
|------|---------|---------|
| 数组和字符串 | 双指针、滑动窗口、前缀和、哈希表 | 两数之和、最长子串 |
| 链表 | 快慢指针、虚拟头节点、递归 | 反转链表、检测环 |
| 栈和队列 | 括号匹配、单调栈、BFS | 有效括号、下一个更大元素 |
| 树和图 | DFS、BFS、递归、迭代 | 二叉树遍历、最短路径 |
| 递归和回溯 | 回溯模板、剪枝优化 | 全排列、N 皇后 |
| 动态规划 | 状态转移方程、记忆化 | 爬楼梯、背包问题 |
| 贪心算法 | 局部最优 | 跳跃游戏、分发饼干 |
| 二分查找 | 左右边界、有序数组 | 搜索插入位置 |
| 双指针 | 对撞指针、快慢指针、滑动窗口 | 删除重复元素 |
| 排序和搜索 | 快排、归并、堆排序 | 排序算法实现 |

## 学习资源

### 项目内文档
- **时间复杂度和空间复杂度详解.md** - Big O Notation 完整教程
  - 常见复杂度对比
  - 实际代码示例
  - 面试技巧和优化方法
  - 练习题（带答案）

- **常见算法分类详解.md** - 10 种算法分类完整指南
  - 数组和字符串（双指针、滑动窗口、前缀和）
  - 链表（快慢指针、虚拟头节点）
  - 栈和队列（括号匹配、单调栈、BFS）
  - 树和图（DFS、BFS、遍历）
  - 递归和回溯（全排列、子集、N 皇后）
  - 动态规划（爬楼梯、背包、股票问题）
  - 贪心算法（局部最优）
  - 二分查找（标准/左/右边界）
  - 双指针（对撞、快慢、滑动窗口）
  - 排序和搜索（快排、归并、堆排序）

### 外部资源
- [LeetCode 中文官网](https://leetcode.cn/)
- [LeetCode 题库](https://leetcode.cn/problemset/)
- [LeetCode 英文官网](https://leetcode.com/)

### 文件说明
- **`__init__.py`** - Python 包标识文件，让目录可以被导入为模块
- **`test_helper.py`** - 测试辅助工具，提供链表、二叉树等数据结构的创建和测试函数

---

祝你刷题愉快！💪
