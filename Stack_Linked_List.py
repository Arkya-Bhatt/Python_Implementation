class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


top = None  # Global pointer like in C


def display():
    global top
    temp = top
    if temp is None:
        print("Stack is empty")
    else:
        print("Displaying Stack:-")
        while temp is not None:
            print(f"{temp.data} -> ", end="")
            temp = temp.next
        print()


def push():
    global top
    item = int(input("Enter Value:- "))
    new_node = Node(item)

    if top is None:
        top = new_node
    else:
        temp = top
        while temp.next is not None:  # traverse till last
            temp = temp.next
        temp.next = new_node

    display()
    print()


def pop():
    global top
    if top is None:
        print("Stack -> EMPTY")
    elif top.next is None:
        top = None
    else:
        left = top
        while left.next is not None:
            right = left
            left = left.next
        right.next = None
    display()
    print()


def main():
    global top
    print("\nStack started\n")
    while True:
        print("1. Push\n"
              "2. Pop\n"
              "3. Display\n"
              "4. Exit\n")
        choice = int(input("Enter choice:- "))

        if choice == 1:
            push()
        elif choice == 2:
            pop()
        elif choice == 3:
            display()
            print()
        elif choice == 4:
            print("Stack exited")
            break
        else:
            print("Enter valid choice\n")


if __name__ == "__main__":
    main()