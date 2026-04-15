import random  # needed for random numbers
import time    # needed to measure speed
def heapify(arr, n, i):
    largest = i        # assume current position is biggest
    left    = 2*i + 1  # left child position in array
    right   = 2*i + 2  # right child position in array

    # if left child exists AND is bigger than current
    if left < n and arr[left] > arr[largest]:
        largest = left

    # if right child exists AND is bigger than current
    if right < n and arr[right] > arr[largest]:
        largest = right

    # if we found something bigger, swap and repeat
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)

    # Step 1: Build a Max Heap from the array
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Step 2: Extract largest element one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]   # move biggest to end
        heapify(arr, i, 0)                 # fix the heap

    return arr

# ── Main program ───────────────────────────────────
numbers = [12, 3, 54, 7, 2, 88, 41]
print("Before sorting:", numbers)

heap_sort(numbers)
print("After sorting: ", numbers)
print("=" * 40)
print("   HEAP SORT PROJECT")
print("=" * 40)
print("1. I will type my own numbers")
print("2. Use random numbers")
choice = input("Choose 1 or 2: ")

if choice == "1":
    raw = input("Type numbers with spaces (e.g. 5 3 9 1): ")
    numbers = list(map(int, raw.split()))

elif choice == "2":
    count = int(input("How many random numbers? "))
    numbers = random.sample(range(1, 500), count)
    print("Random numbers:", numbers)

else:
    print("Wrong choice! Using default.")
    numbers = [10, 5, 3, 8, 1]

print("\nBefore sorting:", numbers)

start = time.time()             # start the timer
heap_sort(numbers)
end   = time.time()             # stop the timer

print("After sorting: ", numbers)
print(f"Time taken: {(end - start)*1000:.4f} milliseconds")
swap_count = 0   # global counter — tracks total swaps

def heapify(arr, n, i):
    global swap_count
    largest = i
    left    = 2*i + 1
    right   = 2*i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        swap_count += 1
        # Print the swap happening
        print(f"  Swap: position {i} and {largest}  -->  {arr}")
        heapify(arr, n, largest)

def heap_sort(arr):
    global swap_count
    swap_count = 0    # reset counter before sorting
    n = len(arr)

    print("\n--- PHASE 1: Building the Heap ---")
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    print("\n--- PHASE 2: Extracting Sorted Items ---")
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        swap_count += 1
        print(f"  Moved biggest ({arr[i]}) to end  -->  {arr}")
        heapify(arr, i, 0)

    print(f"\n  Total swaps used: {swap_count}")
    return arr
