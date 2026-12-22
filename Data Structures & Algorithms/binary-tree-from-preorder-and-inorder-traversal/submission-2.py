from typing import List, Optional

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        indexMap = {val: i for i, val in enumerate(inorder)}
        preIndex = 0

        def build(left, right):
            nonlocal preIndex

            if left > right:
                return None

            root = TreeNode(preorder[preIndex])
            preIndex += 1

            mid = indexMap[root.val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)