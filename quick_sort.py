#!/usr/bin/env python
# coding=utf-8

def quick_sort(arr, start: int, end: int):
    if start >= end:
        return
    pivot = arr[start]
    left = start
    right = end
    while left < right:
        while left < right and arr[right] >= pivot:
            right-=1
        arr[left] = arr[right]

        while left < right and arr[left] <= pivot:
            left += 1
        arr[right] = arr[left]
    arr[left] = pivot
    
    quick_sort(arr, start, left-1)
    quick_sort(arr, left+1, end)

arr = [22, 3, 12, 4, 53, 3331, 2, 11, 6]
print(arr)
quick_sort(arr, 0, len(arr)-1)
print(arr)
