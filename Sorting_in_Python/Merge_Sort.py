from typing import List

def display(arr: List[int], size: int):
    for i in range(size):
        print(arr[i], end=" ")
    print()

def merge(arr: List[int], l: int, m: int, r: int):
    n1 = m-l+1
    n2 = r-m
    L = [0] * n1
    R = [0] * n2
    for i in range(n1):
        L[i] = arr[l+i]
    for j in range(n2):
        R[j] = arr[m+1+j]
    i = 0
    j = 0
    k = l
    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1
    
def merge_sort(arr: List[int], l: int, r: int):
    if l < r:
        m = (l+r)//2
        merge_sort(arr, l, m)
        merge_sort(arr, m+1, r)
        merge(arr, l, m, r)
    
def main():
    print("Merge Sort")
    n = int(input("Enter size of the array:- "))
    a = [0] * n
    print("Enter elements in the array:- ")
    for i in range(n):
        a[i] = int(input())
    print("Before Sorting:- ", end= "")
    display(a, n)
    merge_sort(a, 0, n-1)
    print("After Sorting:- ", end= "")
    display(a, n)

if __name__ == "__main__":
    main()