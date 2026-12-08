class Solution:
    def lowestCommonAncestor(self, root, p, q):

        # If both nodes are smaller, their LCA must be on the left.
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)

        # If both nodes are greater, their LCA must be on the right.
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)

        # If they split sides or one matches root, we found the LCA.
        return root


# Time Complexity: O(h), where h is the height of the BST.
# We move down only one branch of the tree.
#
# Space Complexity: O(h) because of recursive function calls.