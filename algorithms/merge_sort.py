# deadline first, then priority
def comes_first(first, second):
    if first["deadline"] != second["deadline"]:
        return first["deadline"] < second["deadline"]
    return first["priority"] >= second["priority"]


def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(parcels):
    if len(parcels) <= 1:
        return list(parcels)
    middle = len(parcels) // 2
    left = merge_sort(parcels[:middle])
    right = merge_sort(parcels[middle:])
    return merge(left, right)
