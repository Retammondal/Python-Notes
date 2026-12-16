import heapq

# ==============================================================================
# PYTHON BUILT-IN: heapq (Binary Min-Heap / Priority Queue)
# ==============================================================================
# 1. PURPOSE & CORE BEHAVIOR
# - Provides an implementation of the heap queue algorithm (priority queue).
# - Python's `heapq` is strictly a MIN-HEAP by default:
#     * The SMALLEST element is always at index `0` (`heap[0]`).
#     * Parent node <= Child nodes (partially ordered, NOT fully sorted!).
# - Works directly on a standard Python `list` in-place (no special class).
#
# 2. TIME COMPLEXITIES
# - `heapq.heapify(list)`      : O(N)       -> Convert list to min-heap in-place
# - `heapq.heappush(heap, x)`  : O(log N)   -> Insert element while keeping heap order
# - `heapq.heappop(heap)`      : O(log N)   -> Remove & return smallest element
# - `heap[0]` (peek)           : O(1)       -> View smallest element without removing
# - `heapq.nlargest(k, iter)`  : O(N log k) -> Top k largest elements
# - `heapq.nsmallest(k, iter)` : O(N log k) -> Top k smallest elements
# ==============================================================================


print("-----------------------1------------------------")
# 2. BASIC MIN-HEAP OPERATIONS
nums = [20, 5, 15, 2, 10]

# Convert existing list into a min-heap in-place (O(N))
heapq.heapify(nums)
print(nums)                          # [2, 5, 15, 20, 10]  (nums[0] is smallest: 2)

# Push a new element (O(log N))
heapq.heappush(nums, 1)
print(nums[0])                       # 1

# Pop the smallest element (O(log N))
smallest = heapq.heappop(nums)
print(smallest)                      # 1
print(nums[0])                       # 2

# Push then Pop in one step (faster than separate push + pop)
popped = heapq.heappushpop(nums, 3)
print(popped)                        # 2

# Pop then Push in one step (returns old smallest, inserts new value)
replaced = heapq.heapreplace(nums, 100)
print(replaced)                      # 3
print(nums[0])                       # 5


print("-----------------------2------------------------")
# 3. MAX-HEAP TRICK (NEGATE VALUES)
# Multiply numbers by `-1` on push and `-1` again on pop to simulate a Max-Heap!

raw_vals = [10, 40, 20, 5]
max_heap = [-x for x in raw_vals]
heapq.heapify(max_heap)

heapq.heappush(max_heap, -50)        # Push 50 as -50

largest = -heapq.heappop(max_heap)
print(largest)                       # 50
print(-max_heap[0])                  # 40


print("-----------------------3------------------------")
# 4. PRIORITY QUEUE WITH TUPLES (priority, item)
# Compares tuples left to right -> lower priority number pops first!

tasks = []
heapq.heappush(tasks, (2, "Write tests"))
heapq.heappush(tasks, (1, "Fix critical bug"))
heapq.heappush(tasks, (3, "Update docs"))

while tasks:
    priority, task = heapq.heappop(tasks)
    print(priority, task)            # 1 Fix critical bug | 2 Write tests | 3 Update docs

# Tip on Ties:
# If two items share the same priority and aren't comparable (like dicts),
# add a tie-breaker counter: `(priority, counter, item)`.


print("-----------------------4------------------------")
# 5. TOP-K ELEMENTS (nlargest & nsmallest)
scores = [88, 95, 72, 99, 64, 91, 85]

top_3 = heapq.nlargest(3, scores)
bottom_2 = heapq.nsmallest(2, scores)

print(top_3)                         # [99, 95, 91]
print(bottom_2)                      # [64, 72]

# Works with `key=` just like sorted()!
students = [
    {"name": "Amit",  "marks": 82},
    {"name": "Priya", "marks": 96},
    {"name": "Rahul", "marks": 91},
]
top_student = heapq.nlargest(1, students, key=lambda s: s["marks"])
print(top_student)                   # [{'name': 'Priya', 'marks': 96}]