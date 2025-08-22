from typing import List

def display(arr: List[int], size: int):
    for i in range(size):
        print(arr[i], end=" ")
    print()

def selection_sort(arr: List[int], size: int):
    for i in range(size-1):
        min_idx = i
        for j in range(i+1, size):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]

def main():
    print("Quick Sort")
    n = int(input("Enter size of the array:- "))
    a = [0] * n
    print("Enter elements in the array:- ")
    for i in range(n):
        a[i] = int(input())
    print("Before Sorting:- ", end= "")
    display(a, n)
    selection_sort(a, n)
    print("After Sorting:- ", end= "")
    display(a, n)

if __name__ == "__main__":
    main()