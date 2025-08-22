from typing import List

def display(arr: List[int], size: int):
    for i in range(size):
        print(arr[i], end=" ")
    print()
    
def insertion_sort(arr: List[int], size: int):
    for i in range(1, size):
        key = arr[i]
        j = i-1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    
def main():
    print("Insertion Sort")
    n = int(input("Enter size of the array:- "))
    a = [0] * n
    print("Enter elements in the array:- ")
    for i in range(n):
        a[i] = int(input())
    print("Before Sorting:- ", end= "")
    display(a, n)
    insertion_sort(a, n)
    print("After Sorting:- ", end= "")
    display(a, n)

if __name__ == "__main__":
    main()