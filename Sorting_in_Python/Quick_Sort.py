from typing import List

def display(arr: List[int], size: int):
    for i in range(size):
        print(arr[i], end=" ")
    print()
    
def partition(arr: List[int], low: int, high: int):
    pivot = arr[low]
    i = low + 1
    j = high
    temp = 0
    while i < j:
        while arr[i] <= pivot and i <= high:
            i += 1
        while arr[j] > pivot and j >= low:
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
    arr[low], arr[j] = arr[j], arr[low]
    return j

def quick_sort(arr: List[int], low: int, high: int):
    if low < high:
        partition_index = partition(arr, low, high)
        quick_sort(arr, low, partition_index-1)
        quick_sort(arr, partition_index+1, high)

def main():
    print("Quick Sort")
    n = int(input("Enter size of the array:- "))
    a = [0] * n
    print("Enter elements in the array:- ")
    for i in range(n):
        a[i] = int(input())
    print("Before Sorting:- ", end= "")
    display(a, n)
    quick_sort(a, 0, n-1)
    print("After Sorting:- ", end= "")
    display(a, n)

if __name__ == "__main__":
    main()