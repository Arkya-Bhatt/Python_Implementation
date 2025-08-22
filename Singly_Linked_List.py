class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        if self.head is None:
            print("Linked List is empty")
        else:
            print("Displaying Linked List:- ")
            temp = self.head
            while temp is not None:
                print(f"{temp.data} -> ", end="")
                temp = temp.next
            print()

    def add_begin(self, item):
        new_node = Node(item)
        new_node.next = self.head
        self.head = new_node
        self.display()

    def add_end(self, item):
        new_node = Node(item)
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node
        self.display()

    def add_after(self, loc, item):
        new_node = Node(item)
        temp = self.head
        for i in range(loc):
            if temp is None:
                print("Element is absent")
                return
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node
        self.display()

    def delete_begin(self):
        if self.head is None:
            print("Linked List is empty")
        else:
            self.head = self.head.next
        self.display()

    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next is None:
            self.head = None
        else:
            temp = self.head
            while temp.next.next is not None:
                temp = temp.next
            temp.next = None
        self.display()

    def delete_after(self, loc):
        temp = self.head
        for i in range(loc):
            if temp is None or temp.next is None:
                print("Invalid location")
                return
            temp = temp.next
        to_delete = temp.next
        if to_delete is None:
            print("No node to delete after this location")
            return
        temp.next = to_delete.next
        to_delete.next = None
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
        while temp is not None:
            if temp.data == item:
                print("Element is present")
                self.display()
                return
            temp = temp.next
        print("Element not found")
        self.display()


def main():
    sll = SinglyLinkedList()
    print("Singly Linked List started")

    while True:
        print("\n1. Insert Begin\n"
              "2. Insert End\n"
              "3. Insert After\n"
              "4. Delete Begin\n"
              "5. Delete End\n"
              "6. Delete After\n"
              "7. Length of Linked List\n"
              "8. Search\n"
              "9. Display\n"
              "10. Exit\n")

        choice = int(input("Enter choice:- "))

        if choice == 1:
            item = int(input("Enter value:- "))
            sll.add_begin(item)

        elif choice == 2:
            item = int(input("Enter value:- "))
            sll.add_end(item)

        elif choice == 3:
            loc = int(input("Enter location after which to insert (0-based):- "))
            item = int(input("Enter value:- "))
            sll.add_after(loc, item)

        elif choice == 4:
            sll.delete_begin()

        elif choice == 5:
            sll.delete_end()

        elif choice == 6:
            loc = int(input("Enter location after which to delete (0-based):- "))
            sll.delete_after(loc)

        elif choice == 7:
            print("Number of elements =", sll.length())

        elif choice == 8:
            item = int(input("Enter element to search:- "))
            sll.search(item)

        elif choice == 9:
            sll.display()

        elif choice == 10:
            print("Singly Linked List exited")
            break

        else:
            print("Enter valid choice\n")


if __name__ == "__main__":
    main()
