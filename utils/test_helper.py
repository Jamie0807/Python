"""
测试辅助工具

提供一些常用的测试辅助函数，方便快速验证题目答案
"""

from typing import List, Optional


# ============= 链表相关 =============

class ListNode:
    """链表节点定义"""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def create_linked_list(values: List) -> Optional[ListNode]:
    """从列表创建链表"""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head: Optional[ListNode]) -> List:
    """将链表转换为列表"""
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    return values


def print_linked_list(head: Optional[ListNode]) -> None:
    """打印链表"""
    print(linked_list_to_list(head))


# ============= 二叉树相关 =============

class TreeNode:
    """二叉树节点定义"""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def create_binary_tree(values: List) -> Optional[TreeNode]:
    """
    从列表创建二叉树（层序遍历）
    None 表示空节点
    """
    if not values:
        return None
    
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        # 左子节点
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        
        # 右子节点
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    
    return root


def binary_tree_to_list(root: Optional[TreeNode]) -> List:
    """将二叉树转换为列表（层序遍历）"""
    if not root:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    
    # 移除末尾的 None
    while result and result[-1] is None:
        result.pop()
    
    return result


def print_binary_tree(root: Optional[TreeNode]) -> None:
    """打印二叉树"""
    print(binary_tree_to_list(root))


# ============= 测试框架 =============

class TestCase:
    """测试用例类"""
    def __init__(self, input_data, expected_output, description=""):
        self.input_data = input_data
        self.expected_output = expected_output
        self.description = description


def run_tests(solution_method, test_cases: List[TestCase]) -> None:
    """
    运行测试用例
    
    Args:
        solution_method: 要测试的方法
        test_cases: 测试用例列表
    """
    passed = 0
    failed = 0
    
    for i, test_case in enumerate(test_cases, 1):
        try:
            # 解包输入参数
            if isinstance(test_case.input_data, dict):
                result = solution_method(**test_case.input_data)
            elif isinstance(test_case.input_data, (list, tuple)):
                result = solution_method(*test_case.input_data)
            else:
                result = solution_method(test_case.input_data)
            
            # 检查结果
            if result == test_case.expected_output:
                print(f"✅ 测试用例 {i} 通过")
                if test_case.description:
                    print(f"   描述: {test_case.description}")
                passed += 1
            else:
                print(f"❌ 测试用例 {i} 失败")
                if test_case.description:
                    print(f"   描述: {test_case.description}")
                print(f"   期望输出: {test_case.expected_output}")
                print(f"   实际输出: {result}")
                failed += 1
        except Exception as e:
            print(f"❌ 测试用例 {i} 出错")
            if test_case.description:
                print(f"   描述: {test_case.description}")
            print(f"   错误信息: {str(e)}")
            failed += 1
        
        print()
    
    # 打印总结
    total = passed + failed
    print("=" * 50)
    print(f"测试完成: 通过 {passed}/{total}, 失败 {failed}/{total}")
    print("=" * 50)


# ============= 使用示例 =============

if __name__ == "__main__":
    # 链表测试示例
    print("链表测试:")
    head = create_linked_list([1, 2, 3, 4, 5])
    print_linked_list(head)  # 输出: [1, 2, 3, 4, 5]
    print()
    
    # 二叉树测试示例
    print("二叉树测试:")
    root = create_binary_tree([3, 9, 20, None, None, 15, 7])
    print_binary_tree(root)  # 输出: [3, 9, 20, None, None, 15, 7]
    print()
    
    # 测试框架示例
    print("测试框架示例:")
    def add(a, b):
        return a + b
    
    test_cases = [
        TestCase((1, 2), 3, "1 + 2 = 3"),
        TestCase((0, 0), 0, "0 + 0 = 0"),
        TestCase((-1, 1), 0, "-1 + 1 = 0"),
    ]
    
    run_tests(add, test_cases)
