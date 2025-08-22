MAX_SIZE = 5
queue_array = [None] * MAX_SIZE
front = -1
rear = -1


def isFull():
    global rear
    if rear == MAX_SIZE - 1:
        print("Queue -> FULL")
        return True
    print("Queue -> NOT FULL")
    return False


def enQueue():
    global front, rear
    if isFull():
        print("Queue Overflow")
    else:
        if front == -1:
            front = 0
        item = int(input("Enter value:- "))
        rear += 1
        queue_array[rear] = item
        print(f"Enqueued:- {queue_array[rear]}")


def isEmpty():
    global front, rear
    if front == -1 and rear == -1:
        print("Queue -> EMPTY")
        return True
    print("Queue -> NOT EMPTY")
    return False


def deQueue():
    global front, rear
    if isEmpty():
        print("Queue Underflow")
        return
    else:
        print(f"Dequeued:- {queue_array[front]}")
        front += 1
        if front > rear:
            front = rear = -1


def display():
    global front, rear
    if front == -1 and rear == -1:
        print("Queue is EMPTY")
    else:
        print("Displaying Queue:-")
        for i in range(front, rear + 1):
            print(queue_array[i], end=" ")
        print()


def main():
    global front, rear
    print("\nQueue started\n")
    while True:
        print("1. EnQueue\n"
              "2. DeQueue\n"
              "3. IsFull\n"
              "4. IsEmpty\n"
              "5. Display\n"
              "6. Exit\n")
        choice = int(input("Enter choice:- "))

        if choice == 1:
            enQueue()
            print()
        elif choice == 2:
            deQueue()
            print()
        elif choice == 3:
            isFull()
            print()
        elif choice == 4:
            isEmpty()
            print()
        elif choice == 5:
            display()
            print()
        elif choice == 6:
            print("\nQueue exited\n")
            break
        else:
            print("Enter valid choice\n")


if __name__ == "__main__":
    main()
