# 536. Construct Binary Tree from String
# https://leetcode.com/problems/construct-binary-tree-from-string

from typing import Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        command = []
        seen, negative = False, False
        current = 0

        for c in s:
            if c in "()":
                if seen:
                    if negative:
                        current *= -1
                    command.append(current)
                command.append(c)
                negative = False
                current = 0
                seen = False
            else:
                if c == "-":
                    negative = True
                else:
                    current = current * 10 + int(c)
                seen = True
        else:
            if seen:
                if negative:
                    current *= -1
                command.append(current)

        stack = []
        root = None
        for cmd in command:
            try:
                v = int(cmd)
                node = TreeNode(v)

                if root is None:
                    root = node

                if stack:
                    if stack[-1].left is None:
                        stack[-1].left = node
                    else:
                        stack[-1].right = node
                stack.append(node)
            except:
                if cmd == ")":
                    stack.pop()

        return root
