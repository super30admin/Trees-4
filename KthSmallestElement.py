class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        self.count = 0
        self.answer = 0

        # Inorder traversal visits BST values from smallest to largest.
        def inorder(node):
            if not node:
                return False

            if inorder(node.left):
                return True

            # Count each node and stop as soon as we reach k.
            self.count += 1
            if self.count == k:
                self.answer = node.val
                return True

            return inorder(node.right)

        inorder(root)
        return self.answer


# Time Complexity: O(h + k), where h is the tree height;
# we visit nodes until we find the kth smallest element.
#
# Space Complexity: O(h) for the recursion stack.