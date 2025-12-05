class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.height = 1


class AVL:
    def height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def update(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    # Rotations
    def right_rotate(self, a):
        b = a.left
        a.left = b.right
        b.right = a
        self.update(a)
        self.update(b)
        return b

    def left_rotate(self, a):
        b = a.right
        a.right = b.left
        b.left = a
        self.update(a)
        self.update(b)
        return b

    # Insert
    def insert(self, root, val):
        if not root:
            return Node(val)

        if val < root.val:
            root.left = self.insert(root.left, val)
        else:
            root.right = self.insert(root.right, val)

        self.update(root)
        bf = self.get_balance(root)

        # rebalance
        if bf > 1 and val < root.left.val:
            return self.right_rotate(root)
        if bf < -1 and val > root.right.val:
            return self.left_rotate(root)
        if bf > 1 and val > root.left.val:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)
        if bf < -1 and val < root.right.val:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    # Helper
    def min_node(self, node):
        while node.left:
            node = node.left
        return node

    # Delete
    def delete(self, root, val):
        if not root:
            return root

        if val < root.val:
            root.left = self.delete(root.left, val)
        elif val > root.val:
            root.right = self.delete(root.right, val)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            temp = self.min_node(root.right)
            root.val = temp.val
            root.right = self.delete(root.right, temp.val)

        self.update(root)
        bf = self.get_balance(root)

        # rebalance
        if bf > 1 and self.get_balance(root.left) >= 0:
            return self.right_rotate(root)
        if bf < -1 and self.get_balance(root.right) <= 0:
            return self.left_rotate(root)
        if bf > 1 and self.get_balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)
        if bf < -1 and self.get_balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root
