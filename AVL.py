# Node class (represents 1 node)
class Node:
    def __init__(self, value):
        self.value = value     # The number stored in the node
        self.left = None       # Pointer to left child
        self.right = None      # Pointer to right child
        self.height = 1        # Height of the node (important for AVL)

# AVL Tree class
class AVLTree:
    def __init__(self):
        self.root = None       # Start with empty tree


    # Function to get height of node
    def height(self, node):
        if not node:           # If node does not exist -> height = 0
            return 0
        return node.height     # Otherwise return the node's height


    # Function to compute balance factor
    # BF = height(left) - height(right)
    def balance(self, node):
        if not node:
            return 0
        return self.height(node.left) - self.height(node.right)


    # INSERT NODE
    def insert(self, root, value):

        #Normal BST insertion 
        if not root:                   # If subtree is empty
            return Node(value)         # Create a new node

        elif value < root.value:       # Go left if value is smaller
            root.left = self.insert(root.left, value)
        else:                          # Go right if value is bigger
            root.right = self.insert(root.right, value)


        #Update height
        root.height = 1 + max(self.height(root.left),
                              self.height(root.right))

        #Check balance factor
        balance = self.balance(root)


        #Fix imbalance cases

        # 1.Left Left
        if balance > 1 and value < root.left.value:
            return self.right_rotate(root)

        #2: Right Right
        if balance < -1 and value > root.right.value:
            return self.left_rotate(root)

        #Left Right
        if balance > 1 and value > root.left.value:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Case 4: Right Left
        if balance < -1 and value < root.right.value:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)


        # Return the unchanged node
        return root



    # DELETE NODE
    def delete(self, root, value):
        if not root:                     # If tree/subtree is empty
            return root


        # ---- Step 1: Normal BST deletion ----
        if value < root.value:           # Go left
            root.left = self.delete(root.left, value)

        elif value > root.value:         # Go right
            root.right = self.delete(root.right, value)

        else:
            # Node found

            # Case 1: No left child
            if not root.left:
                temp = root.right        # Replace node with right child
                root = None              # Delete node
                return temp

            # Case 2: No right child
            elif not root.right:
                temp = root.left         # Replace node with left child
                root = None
                return temp

            # Case 3: Node has both children
            temp = self.min_value_node(root.right)  # Find smallest in right subtree
            root.value = temp.value     # Copy value
            # Delete the inorder successor
            root.right = self.delete(root.right, temp.value)


        # If tree is now empty after deletion
        if not root:
            return root


        # ---- Step 2: Update height ----
        root.height = 1 + max(self.height(root.left),
                              self.height(root.right))


        # ---- Step 3: Check balance ----
        balance = self.balance(root)


        # ---- Step 4: Fix imbalance ----

        # Case 1: Left Left
        if balance > 1 and self.balance(root.left) >= 0:
            return self.right_rotate(root)

        # Case 2: Right Right
        if balance < -1 and self.balance(root.right) <= 0:
            return self.left_rotate(root)

        # Case 3: Left Right
        if balance > 1 and self.balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Case 4: Right Left
        if balance < -1 and self.balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)


        return root



    # LEFT ROTATION
    def left_rotate(self, z):
        y = z.right            # y becomes root of subtree
        T2 = y.left            # Save left subtree of y

        # Perform rotation
        y.left = z             # z becomes left child of y
        z.right = T2           # Attach saved subtree

        # Update heights
        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        # Return new root
        return y



    # RIGHT ROTATION
    def right_rotate(self, z):
        y = z.left             # y becomes root of subtree
        T3 = y.right           # Save right subtree of y

        # Perform rotation
        y.right = z            # z becomes right child of y
        z.left = T3            # Attach saved subtree

        # Update heights
        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        # Return new root
        return y


    # Find the smallest node in a subtree
    def min_value_node(self, root):
        current = root
        while current.left:          # Go to the leftmost node
            current = current.left
        return current


    # SEARCH
    def search(self, root, value):
        if not root or root.value == value:   # Found or not found
            return root

        if root.value < value:                # Search in right subtree
            return self.search(root.right, value)

        return self.search(root.left, value)  # Search in left subtree


    # Simple wrapper functions
    def insert_value(self, value):
        self.root = self.insert(self.root, value)

    def delete_value(self, value):
        self.root = self.delete(self.root, value)

    def search_value(self, value):
        return self.search(self.root, value)



# Example usage
if __name__ == "__main__":
    tree = AVLTree()

    # Insert nodes
    tree.insert_value(10)
    tree.insert_value(20)
    tree.insert_value(30)
    tree.insert_value(40)
    tree.insert_value(50)

    print("Tree after insertion:")

    # In-order traversal prints sorted numbers
    def inorder_traversal(root):
        if root:
            inorder_traversal(root.left)
            print(root.value),       # Print node
            inorder_traversal(root.right)

    inorder_traversal(tree.root)
    print()

    # Delete value
    tree.delete_value(20)
    print("Tree after deletion of 20:")
    inorder_traversal(tree.root)
    print()

    # Search for value
    result = tree.search_value(30)
    if result:
        print("Node found")
    else:
        print("Node not found")
