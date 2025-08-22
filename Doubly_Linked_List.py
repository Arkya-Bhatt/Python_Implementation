class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        if self.head is None:
            print("Linked List is empty")
        else:
            print("Displaying Doubly Linked List:-")
            temp = self.head
            while temp is not None:
                print(f"{temp.data}, ", end="")
                temp = temp.next
            print()

    def add_begin(self, item):
        new_node = Node(item)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.display()

    def add_end(self, item):
        new_node = Node(item)
        if self.head is None:
            self.head = new_node
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.next = new_node
            new_node.prev = curr
        self.display()

    def add_after(self, loc, item):
        new_node = Node(item)
        curr = self.head
        for i in range(loc):
            if curr is None:
                print("Element is absent")
                return
            curr = curr.next
        if curr is None:
            print("Invalid location")
            return
        new_node.next = curr.next
        new_node.prev = curr
        if curr.next is not None:
            curr.next.prev = new_node
        curr.next = new_node
        self.display()

    def remove_begin(self):
        if self.head is None:
            print("Doubly Linked List is empty")
        elif self.head.next is None:
            self.head = None
        else:
            self.head = self.head.next
            self.head.prev = None
        self.display()

    def remove_end(self):
        if self.head is None:
            print("Doubly Linked List is empty")
        elif self.head.next is None:
            self.head = None
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.prev.next = None
        self.display()

    def remove_after(self, loc):
        if self.head is None:
            print("Doubly Linked List is empty")
            return
        curr = self.head
        for i in range(loc):
            if curr is None or curr.next is None:
                print("Invalid location")
                return
            curr = curr.next
        temp = curr.next
        if temp is None:
            print("No node to delete after this location")
            return
        curr.next = temp.next
        if temp.next is not None:
            temp.next.prev = curr
        temp.next = None
        temp.prev = None
        self.display()

    def length(self):
        count = 0
        temp = self.head
        while temp is not None:
            count += 1
            temp = temp.next
        return count

    def search(self, item):
        temp = self.head
        found = False
        while temp is not None:
            if temp.data == item:
                found = True
                break
            temp = temp.next
        if found:
            print("Element is present")
        else:
            print("Element not found")
        self.display()


def main():
    dll = DoublyLinkedList()
    print("Doubly Linked List started")

    while True:
        print("\n1. Insert Begin\n"
              "2. Insert End\n"
              "3. Insert After\n"
              "4. Delete Begin\n"
              "5. Delete End\n"
              "6. Delete After\n"
              "7. Length Of Doubly Linked List\n"
              "8. Search\n"
              "9. Display\n"
              "10. Exit\n")

        choice = int(input("Enter choice:- "))

        if choice == 1:
            item = int(input("Enter value:- "))
            dll.add_begin(item)

        elif choice == 2:
            item = int(input("Enter value:- "))
            dll.add_end(item)

        elif choice == 3:
            loc = int(input("Enter location after which to insert (0-based):- "))
            item = int(input("Enter value:- "))
            dll.add_after(loc, item)

        elif choice == 4:
            dll.remove_begin()

        elif choice == 5:
            dll.remove_end()

        elif choice == 6:
            loc = int(input("Enter location after which to delete (0-based):- "))
            dll.remove_after(loc)

        elif choice == 7:
            print("Number of elements =", dll.length())
            dll.display()

        elif choice == 8:
            item = int(input("Enter element to search:- "))
            dll.search(item)

        elif choice == 9:
            dll.display()

        elif choice == 10:
            print("Doubly Linked List exited")
            break

        else:
            print("Enter valid choice")


if __name__ == "__main__":
    main()
