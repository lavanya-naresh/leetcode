# 1740. Find Distance in a Binary Tree
# https://leetcode.com/problems/find-distance-in-a-binary-tree/

"""
GIVEN:
Root of a binary tree
integer values of 2 nodes p and q

RETURN:
Distance between nodes of value p and q in the binary tree = number of edges between the two nodes

CONSTRAINTS:
1. The number of nodes in the tree is in the range [1, 10^4].
2. The value of each node is unique.
3. The range of node values is [0, 10^9].
4. Both p and q are values in the tree.

APPROACH:
1. Find the lowest common ancestor (LCA) of nodes p and q.
2. Find the distance from the LCA to node p.
3. Find the distance from the LCA to node q.

POSSIBLE CASES:
1. If p and q are the same node, the distance is 0.
2. If either p or q is the LCA, the distance is the distance from the LCA to the other node.
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDistance(self, root: TreeNode | None, p: int, q: int) -> int:
        if p == q:
            return 0

        stack = [root]
        path = []
        path_to_p = None
        path_to_q = None

        while stack:
            node = stack.pop()

            if node is None:
                # All descendants of the current path's last node are done.
                path.pop()
                continue

            path.append(node.val)

            if node.val == p:
                path_to_p = path.copy()
            if node.val == q:
                path_to_q = path.copy()

            if path_to_p is not None and path_to_q is not None:
                break

            # This marker is processed after both children.
            stack.append(None)
            if node.right is not None:
                stack.append(node.right)
            if node.left is not None:
                stack.append(node.left)

        common = 0
        while (
            common < len(path_to_p)
            and common < len(path_to_q)
            and path_to_p[common] == path_to_q[common]
        ):
            common += 1

        return len(path_to_p) + len(path_to_q) - 2 * common
