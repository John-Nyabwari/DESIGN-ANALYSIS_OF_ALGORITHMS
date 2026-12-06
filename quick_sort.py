

def partition(A, low, high):
    pivot = A[low]          # always the 1st value
    i = low
    j = high

    while i < j:
        # increment i while A[i] <= pivot
        while i < high and A[i] <= pivot:
            i += 1
        # decrement j while A[j] > pivot
        while A[j] > pivot:
            j -= 1
        # if i < j, swap A[i] and A[j]
        if i < j:
            A[i], A[j] = A[j], A[i]

    # i >= j: swap the pivot with A[j]; pivot is now in its final position
    A[low], A[j] = A[j], A[low]
    return j


def quick_sort(A, low, high):
    if low < high:
        mid = partition(A, low, high)
        print(f"QuickSort({low}, {high}): pivot = {A[mid]}, mid = {mid}, A = {A}")
        quick_sort(A, low, mid - 1)    # left part
        quick_sort(A, mid + 1, high)   # right part


if __name__ == "__main__":
    A = [10, 15, 20, 30, 40]
    print("Before:", A)
    quick_sort(A, 0, len(A) - 1)
    print("After: ", A)
