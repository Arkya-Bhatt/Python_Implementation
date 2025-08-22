class Node:
    def __init__(self, data: int):
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
        
    def pre_order(self, root: Node):
        if root:
            print(root.data, end=" ")
            self.pre_order(root.left)
            self.pre_order(root.right)

    def in_order(self, root: Node):
        if root:
            self.in_order(root.left)
            print(root.data, end=" ")
            self.in_order(root.right)
            
    def post_order(self, root: Node):
        if root:
            self.post_order(root.left)
            self.post_order(root.right)
            print(root.data, end=" ")

def main():
    bst = BST()
    print("Binary Search Tree Traversal started")
    p = Node(8)
    p1 = Node(2)
    p2 = Node(10)
    p11 = Node(1)
    p22 = Node(20)
    p.left = p1
    p.right = p2
    p1.left = p11
    p2.right = p22
    print("\nPre Order Traversal:- ")
    bst.pre_order(p)
    print("\nIn Order Traversal:- ")
    bst.in_order(p)
    print("\nPost Order Traversal:- ")
    bst.post_order(p)
    print("\nBinary Search Tree Traversal exited")
    return 0

if __name__ == "__main__":
    main()