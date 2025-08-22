max_size = 5
stack_array = []
top = -1


def isFull():
    global top
    if top >= (max_size - 1):
        print("Stack -> FULL")
        return True
    print("Stack -> NOT FULL")
    return False


def push():
    global top
    if isFull():
        print("Stack Overflow")
    else:
        item = int(input("Enter value:- "))
        top += 1
        stack_array.append(item)
        print(f"Pushed:- {item}")


def isEmpty():
    global top
    if top <= -1:
        print("Stack -> EMPTY")
        return True
    print("Stack -> NOT EMPTY")
    return False


def pop():
    global top
    if isEmpty():
        print("Stack Underflow")
    else:
        print(f"Popped:- {stack_array[top]}")
        stack_array.pop()
        top -= 1


def display():
    global top
    if top <= -1:
        print("Stack is EMPTY")
    else:
        print("Displaying Stack:-")
        for i in range(top + 1):
            print(stack_array[i], end=" ")
        print()


def main():
    global top
    print("\nStack started\n")
    while True:
        print("1. Push\n"
              "2. Pop\n"
              "3. IsFull\n"
              "4. IsEmpty\n"
              "5. Display\n"
              "6. Exit\n")
        choice = int(input("Enter choice:- "))

        if choice == 1:
            push()
            print()
        elif choice == 2:
            pop()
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
            print("\nStack exited")
            break
        else:
            print("Enter valid choice\n")


if __name__ == "__main__":
    main()