"""Implement a binary search tree with insertion and in-order traversal."""
class TreeNode:
    """
    Represent a node containing data and references to its 
    child node.
    """
    def __init__(self, data, left=None, right=None):
        """
        Initializing a node with data and optional left and right children.
        """
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        """
        Return a readable string representation of the node."""
        return f'TreeNode(data={self.data}, left={self.left}, right={self.right})'

class BinarySearchTree:
    """
    Build a binary search tree and provide access to its nodes and sorted values.
    """
    def __init__(self, tree_data):
        """
        Build a binary search tree by inserting values in the given order.
        """
        self.root = TreeNode(tree_data[0])

        for value in tree_data[1:]:
            current = self.root
            while True:
                if value <= current.data:
                    if current.left is None:
                        current.left = TreeNode(value)
                        break
                    else:
                        current = current.left
                else:
                    if current.right is None:
                        current.right = TreeNode(value)
                        break
                    else:
                        current = current.right
        

    def data(self):
        """Return the root node of the binary search tree"""
        return self.root

    def sorted_data(self):
        """Return all stored values in ascending order using in-order traversal.
        """
        results = []

        def traverse(node):
            """
            Visit nodes recursively in left-root-right order
            """
            if node is None:
                return
            
            traverse(node.left)
            results.append(node.data)
            traverse(node.right)
        traverse(self.root)
        return results