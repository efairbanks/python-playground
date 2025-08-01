# TODO:
# - figure out how to debug Python

from functools import reduce

def euclid(k, n):
    # handle edge cases
    if(n == 0): return []
    if(k == 0): return [0]*n
    # generate an array of arrays of k 1s (head array)
    head_array = [[1] for _ in range(k)]
    # generate an array of arrays of (n-k) 0s (tail array)
    tail_array = [[0] for _ in range(n-k)]
    # concat each tail array to each head array round-robin keeping track of head-array index
    head_array_index = 0
    # skip algorithm if we only have one element to initially distribute
    while len(tail_array) > 1:
        while len(tail_array) > 0:
            head_array[head_array_index] = head_array[head_array_index] + tail_array.pop()
            head_array_index = (head_array_index + 1) % len(head_array)
        if head_array_index == 0 or head_array_index == (len(head_array) - 1):
            # if head-array index is equal to (len(head) - 1) or 0, break
            break
        else:
            # else split head-array at round robin index, putting the right side into the tail-array
            tail_array = head_array[head_array_index:]
            head_array = head_array[:head_array_index]
            # reset head-array round-robin index and repeat distribution step
            head_array_index = 0
    # flatten arrays, concatenate to each other, return
    return reduce(lambda x, y: x + y, head_array, []) + reduce(lambda x, y: x + y, tail_array, [])

euclid_tests = [
    {"k": 0, "n": 0, "expected": []},
    {"k": 0, "n": 1, "expected": [0]},
    {"k": 1, "n": 1, "expected": [1]},
    {"k": 0, "n": 2, "expected": [0, 0]},
    {"k": 1, "n": 2, "expected": [1, 0]},
    {"k": 2, "n": 2, "expected": [1, 1]},
    {"k": 0, "n": 3, "expected": [0, 0, 0]},
    {"k": 1, "n": 3, "expected": [1, 0, 0]},
    {"k": 2, "n": 3, "expected": [1, 1, 0]},
    {"k": 3, "n": 3, "expected": [1, 1, 1]},
    {"k": 0, "n": 4, "expected": [0, 0, 0, 0]},
    {"k": 1, "n": 4, "expected": [1, 0, 0, 0]},
    {"k": 2, "n": 4, "expected": [1, 0, 1, 0]},
    {"k": 3, "n": 4, "expected": [1, 1, 1, 0]},
    {"k": 4, "n": 4, "expected": [1, 1, 1, 1]},
    {"k": 0, "n": 5, "expected": [0, 0, 0, 0, 0]},
    {"k": 1, "n": 5, "expected": [1, 0, 0, 0, 0]},
    {"k": 2, "n": 5, "expected": [1, 0, 0, 1, 0]},
    {"k": 3, "n": 5, "expected": [1, 0, 1, 0, 1]},
    {"k": 4, "n": 5, "expected": [1, 1, 1, 1, 0]},
    {"k": 5, "n": 5, "expected": [1, 1, 1, 1, 1]},
]

def main():
    for test in euclid_tests:
        if(euclid(test["k"], test["n"]) != test["expected"]):
            print(f"Failed test: {test}")
            return
    print("All tests passed")

if __name__ == "__main__":
    main()
