class Node:
    def __init__(self, data: int):
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def create_node(self, item: int):
        return Node(item)

    def insert(self, root: Node, val: int):
        if root is None:
            return self.create_node(val)
        if val < root.data:
            root.left = self.insert(root.left, val)
        elif val > root.data:
            root.right = self.insert(root.right, val)
        return root

    def min_value_node(self, temp: Node):
        curr = temp
        while curr and curr.left is not None:
            curr = curr.left
        return curr

    def delete(self, root: Node, val: int):
        if root is None:
            return root
        if val < root.data:
            root.left = self.delete(root.left, val)
        elif val > root.data:
            root.right = self.delete(root.right, val)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            temp = self.min_value_node(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)
        return root
    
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
    r = None
    print("Binary Search Tree started")

    while True:
        print("\n1. Insert\n"
              "2. Delete\n"
              "3. Pre Order\n"
              "4. In Order\n"
              "5. Post Order\n"
              "6. Exit\n")

        choice = int(input("Enter choice:- "))

        if choice == 1:
            item = int(input("Enter value to insert:- "))
            r = bst.insert(r, item)
            print(f"Inserted:- {item}")
            print()

        elif choice == 2:
            item = int(input("Enter value to delete:- "))
            r = bst.delete(r, item)
            print(f"Deleted:- {item}")
            print()
        
        elif choice == 3:
            print("Pre Order Traversal:- ", end="")
            bst.pre_order(r)
            print()

        elif choice == 4:
            print("In Order Traversal:- ", end="")
            bst.in_order(r)
            print()
        
        elif choice == 5:
            print("Post Order Traversal:- ", end="")
            bst.post_order(r)
            print()

        elif choice == 6:
            print("Binary Search Tree exited")
            break

        else:
            print("Enter valid choice")


if __name__ == "__main__":
    main()