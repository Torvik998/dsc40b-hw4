import random

def knn_distance(arr, q, k):
    distances = [(abs(x - q), x) for x in arr]
    def quickselect(items, left, right, target):
        if left == right:
            return items[left]
        pivot_idx = random.randint(left, right)
        items[pivot_idx], items[right] = items[right], items[pivot_idx]
        pivot_val = items[right][0]
        wall = left
        
        for i in range(left, right):
            if items[i][0] < pivot_val:
                items[wall], items[i] = items[i], items[wall]
                wall += 1
        items[wall], items[right] = items[right], items[wall]

        if wall == target:
            return items[wall]
        elif target < wall:
            return quickselect(items, left, wall - 1, target)
        else:
            return quickselect(items, wall + 1, right, target)
    return quickselect(distances, 0, len(distances) - 1, k - 1)