#!/usr/bin/env python
# coding=utf-8
#!/usr/bin/env python
# coding=utf-8
def quick_sort(arr, start:int, end:int):
    if(start >= end):
        return
    
    pivot = arr[start]
    left = start
    right = end

    while right < left:
        while right < left and pivot <= arr[right]:
            right-=1
        arr[right] = arr[left]
        while right < left and pivot >= arr[left]:
            left+=1
        arr[left] = arr[right]

    arr[left] = pivot
    quick_sort(arr, start, left-1)
    quick_sort(arr, left+1, end)

arr = [6,4,3,1,12,34,6,756,32,22]

print(arr)
print(list(filter(lambda x:x<30, arr)))
quick_sort(arr, 0, len(arr)-1)
print(arr)
