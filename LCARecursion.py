class Solution:
    def lowestCommonAncestor(self, root, p, q):

        # If we reach an empty node or find p or q, return immediately.
        if not root or root == p or root == q:
            return root

        # Search both sides because this is not a BST.
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # If both sides find a target, the current root is their LCA.
        if left and right:
            return root

        # Otherwise, return whichever side found a target.
        return left if left else right


# Time Complexity: O(n) because we may visit every node in the tree.
#
# Space Complexity: O(h) for the recursion stack, where h is
# the height of the tree. In the worst case, O(n).