# Smart Delivery Planner

DAA capstone project in Python. It is a small menu program for a courier: it sorts parcels, picks which parcels to carry within a weight limit, finds shortest distances and makes a delivery route.

The data in `data/` is made up for testing, so the distances are not real.

## Algorithms used

- Merge Sort: sorts parcels by deadline. If the deadline is the same, higher priority comes first.
- 0/1 Knapsack (Dynamic Programming): picks parcels with the most total priority within the weight limit.
- Dijkstra: finds the shortest distance from one place to the others.
- Nearest Neighbor: goes to the closest place not visited yet, then comes back to the warehouse.

| Algorithm | Time | Space |
|---|---|---|
| Merge Sort | O(n log n) | O(n) |
| Knapsack | O(nW) | O(nW) |
| Dijkstra | O((V+E) log V) | O(V+E) |
| Nearest Neighbor | O(k(V+E) log V + k²) | O(V+E) |

n = parcels, W = capacity, V = places, E = roads, k = places to deliver. The list of roads driven is not counted in space.

## Project structure

```
main.py          menu
benchmark.py     performance tests and chart
algorithms/      the 4 algorithms
data/            parcels.csv, roads.csv
tests/           test_algorithms.py
results/         runtime results and chart
screenshots/     output screenshots
requirements.txt
```

## How to run

```
pip install -r requirements.txt
python main.py
```

Choose a number from 1 to 7 in the menu.

## How to run tests

```
python -m unittest discover -s tests -v
```

There are 11 tests.

## How to run performance tests

```
python benchmark.py
```

Option 6 in the menu does the same. Both replace the old files in `results/`.

## Results

Each algorithm was run 5 times and the average time was taken.

| Algorithm | Small input | Big input |
|---|---|---|
| Merge Sort | 100 parcels: 0.27 ms | 2000 parcels: 12.46 ms |
| Knapsack | 50 parcels, capacity 100: 0.78 ms | 500 parcels, capacity 1000: 95.45 ms |
| Dijkstra | 100 places: 0.16 ms | 2000 places: 6.74 ms |
| Nearest Neighbor | 10 places: 0.41 ms | 200 places: 126.63 ms |

All results are in `results/runtime_results.csv`.

![Runtime chart](results/runtime_chart.png)

Time mostly goes up when the input gets bigger. It changes a bit every run, which is why Merge Sort took slightly longer for 1000 parcels than for 2000 here.

## Limitations

- Knapsack does not check deadlines.
- The route does not check deadlines or traffic.
- Weight must be a whole number.
- Only one courier.
- Nearest Neighbor may not give the shortest route.
