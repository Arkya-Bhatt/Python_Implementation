class Node:
    def __init__(self, data: int):
        self.data = data
        self.next = None


# global front and rear pointers
front = None
rear = None


def display():
    global front
    temp = front
    if temp is None:
        print("Queue is empty")
    else:
        print("Displaying Queue:-")
        while temp is not None:
            print(f"{temp.data} -> ", end="")
            temp = temp.next
        print()


def enQueue():
    global front, rear
    item = int(input("Enter Value:- "))
    new_node = Node(item)

    if front is None:  # queue is empty
        front = new_node
        rear = new_node
    else:
        rear.next = new_node
        rear = new_node

    display()
    print()


def deQueue():
    global front, rear
    if front is None:
        print("Queue -> EMPTY")
    else:
        print(f"Dequeued: {front.data}")
        front = front.next
        if front is None:  # queue became empty
            rear = None
    display()
    print()


def main():
    print("\nQueue started\n")
    while True:
        print("1. EnQueue\n"
              "2. DeQueue\n"
              "3. Display\n"
              "4. Exit\n")
        choice = int(input("Enter choice:- "))

        if choice == 1:
            enQueue()
        elif choice == 2:
            deQueue()
        elif choice == 3:
            display()
            print()
        elif choice == 4:
            print("Queue exited")
            break
        else:
            print("Enter valid choice\n")


if __name__ == "__main__":
    main()
