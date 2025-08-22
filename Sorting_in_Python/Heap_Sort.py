from typing import List

def display(arr: List[int], size: int):
    for i in range(size):
        print(arr[i], end=" ")
    print()
    
def heapify(arr: List[int], size: int, i: int):
    largest = i
    left = (2*i)+1
    right = (2*i)+2
    if (left < size) and (arr[left] > arr[largest]):
        largest = left
    if (right < size) and (arr[right] > arr[largest]):
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, size, largest)
        
def heap_sort(arr: List[int], size: int):
    for i in range((size//2)-1, -1, -1):
        heapify(arr, size, i)
    for j in range(size-1, -1, -1):
        arr[0], arr[j] = arr[j], arr[0]
        heapify(arr, j, 0)
        
def main():
    print("Heap Sort")
    n = int(input("Enter size of the array:- "))
    a = [0] * n
    print("Enter elements in the array:- ")
    for i in range(n):
        a[i] = int(input())
    print("Before Sorting:- ", end= "")
    display(a, n)
    heap_sort(a, n)
    print("After Sorting:- ", end= "")
    display(a, n)

if __name__ == "__main__":
    main()