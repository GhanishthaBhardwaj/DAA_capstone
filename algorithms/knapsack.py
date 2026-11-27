# table[i][w] = best priority using first i parcels
def knapsack(parcels, capacity):
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")
    n = len(parcels)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        priority = parcels[i - 1]["priority"]
        for w in range(capacity + 1):
            table[i][w] = table[i - 1][w]
            if weight <= w:
                take = table[i - 1][w - weight] + priority
                if take > table[i][w]:
                    table[i][w] = take
    # trace back
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if table[i][w] != table[i - 1][w]:
            selected.append(parcels[i - 1])
            w -= parcels[i - 1]["weight"]
    selected.reverse()
    total_weight = sum(parcel["weight"] for parcel in selected)
    total_priority = table[n][capacity]
    return selected, total_weight, total_priority, table
