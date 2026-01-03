def quicksort(arr):
    if len(arr) <= 1:
        return

    stack = [(0, len(arr) - 1)]
    
    while stack:
        low, high = stack.pop()
        if low < high:
            pivot = arr[low]
            i = low - 1
            j = high + 1

            while True:
                i += 1
                while arr[i] < pivot:
                    i += 1
                    yield (arr, (), (i, j), (low, high), False, False)
                j -= 1
                while arr[j] > pivot:
                    j -= 1
                    yield (arr, (), (i, j), (low, high), False, False)
                if i >= j:
                    break
                arr[i], arr[j] = arr[j], arr[i]
                yield (arr, (), (i, j), (low, high), True, False)
            stack.append((low, j))
            stack.append((j + 1, high))

def shellsort(arr):
    n = len(arr)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
                yield (arr, (), (i, j), (), True, False)
            arr[j] = temp
        gap //= 2

def mergesort(arr):
    n = len(arr)
    size = 1

    while size < n:
        left = 0
        while left < n - size:
            mid = left + size - 1
            right = min(left + 2 * size - 1, n - 1)

            temp = []
            i, j = left, mid + 1

            while i <= mid and j <= right:
                if arr[i] <= arr[j]:
                    temp.append(arr[i])
                    i += 1
                else:
                    temp.append(arr[j])
                    j += 1
                yield (arr, temp, (i, j), (left, mid, right), True, True)

            while i <= mid:
                temp.append(arr[i])
                i += 1
                yield (arr, temp, (i,), (left, mid, right), True, True)
            while j <= right:
                temp.append(arr[j])
                j += 1
                yield (arr, temp, (j,), (left, mid, right), True, True)

            for k in range(len(temp)):
                arr[left + k] = temp[k]
                # yield (arr, temp, (left + k,), (left, right), True, False)

            left += 2 * size
            yield (arr, temp, (left + k,), (left, right), True, False)
        size *= 2

def bubblesort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                yield (arr, (), (j, j + 1), (), True, False)

def heapsort(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        root = i
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2
            if left < n and arr[left] > arr[largest]:
                largest = left
            if right < n and arr[right] > arr[largest]:
                largest = right
            if largest == root:
                break
            arr[root], arr[largest] = arr[largest], arr[root]
            root = largest
            yield (arr, (), (root, largest), (), True, False)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heap_size = i
        root = 0
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2
            if left < heap_size and arr[left] > arr[largest]:
                largest = left
            if right < heap_size and arr[right] > arr[largest]:
                largest = right
            if largest == root:
                break
            arr[root], arr[largest] = arr[largest], arr[root]
            root = largest
            yield (arr, (), (root, largest), (), True, False)

def selectionsort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
            yield (arr, (), (j ,i), (), False, False)
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        yield (arr, (), (min_idx, i), (), True, False)

def binaryinsertionsort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        left, right = 0, i
        while left < right:
            mid = (left + right) // 2
            if arr[mid] > key:
                right = mid
            else:
                left = mid + 1
            yield (arr, (), (left, right), (), False, False)
        for j in range(i, left, -1):
            arr[j] = arr[j - 1]
            # yield (arr, (), (j, left), (), True, False)
        arr[left] = key
        yield (arr, (), (left,), (), True, False)