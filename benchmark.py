import csv
import os
import random
import time
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from algorithms.dijkstra import build_graph, dijkstra
from algorithms.knapsack import knapsack
from algorithms.merge_sort import merge_sort
from algorithms.nearest_neighbor import nearest_neighbor

RESULTS_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
REPEATS = 5
SORT_SIZES = [100, 500, 1000, 2000]
KNAPSACK_SIZES = [(50, 100), (100, 200), (200, 500), (500, 1000)]
GRAPH_SIZES = [100, 500, 1000, 2000]
ROUTE_SIZES = [10, 50, 100, 200]


def make_parcels(count):
    parcels = []
    for i in range(count):
        parcels.append({
            "parcel_id": "P" + str(i),
            "weight": random.randint(1, 20),
            "priority": random.randint(1, 10),
            "deadline": random.randint(9, 18),
        })
    return parcels


def make_graph(vertices):
    roads = []
    # keeps graph connected
    for v in range(1, vertices):
        roads.append((random.randrange(v), v, random.randint(1, 50)))
    for _ in range(2 * vertices):
        a, b = random.sample(range(vertices), 2)
        roads.append((a, b, random.randint(1, 50)))
    return build_graph(roads)


def average_time(function, *arguments):
    total = 0
    for _ in range(REPEATS):
        start = time.perf_counter()
        function(*arguments)
        total += time.perf_counter() - start
    return total / REPEATS


def add_result(results, algorithm, size, capacity, seconds):
    results.append({"algorithm": algorithm, "input_size": size,
                    "capacity": capacity, "average_runtime_seconds": seconds})
    print(f"{algorithm:<18}size={size:<6}capacity={capacity:<6}{seconds:.6f} s")


def measure():
    random.seed(42)
    results = []
    for size in SORT_SIZES:
        parcels = make_parcels(size)
        add_result(results, "Merge Sort", size, "N/A", average_time(merge_sort, parcels))
    for size, capacity in KNAPSACK_SIZES:
        parcels = make_parcels(size)
        add_result(results, "Knapsack DP", size, capacity, average_time(knapsack, parcels, capacity))
    for size in GRAPH_SIZES:
        graph = make_graph(size)
        add_result(results, "Dijkstra", size, "N/A", average_time(dijkstra, graph, 0))
    for size in ROUTE_SIZES:
        graph = make_graph(size + 1)
        locations = list(range(1, size + 1))
        add_result(results, "Nearest Neighbor", size, "N/A",
                   average_time(nearest_neighbor, graph, locations, 0))
    return results


def save_csv(results, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["algorithm", "input_size", "capacity", "average_runtime_seconds"])
        for row in results:
            writer.writerow([row["algorithm"], row["input_size"], row["capacity"],
                             f"{row['average_runtime_seconds']:.8f}"])


def draw_panel(axis, results, algorithm, x_label):
    sizes = []
    times = []
    for row in results:
        if row["algorithm"] == algorithm:
            if algorithm == "Knapsack DP":
                sizes.append(row["input_size"] * row["capacity"])
            else:
                sizes.append(row["input_size"])
            times.append(row["average_runtime_seconds"] * 1000)
    axis.plot(sizes, times, marker="o")
    axis.set_title(algorithm)
    axis.set_xlabel(x_label)
    axis.set_ylabel("Average time (ms)")
    axis.grid(True)


def save_chart(results, filename):
    figure, axes = plt.subplots(2, 2, figsize=(11, 8))
    draw_panel(axes[0][0], results, "Merge Sort", "Number of parcels")
    draw_panel(axes[0][1], results, "Knapsack DP", "Parcels x capacity (DP table size)")
    draw_panel(axes[1][0], results, "Dijkstra", "Number of vertices")
    draw_panel(axes[1][1], results, "Nearest Neighbor", "Number of delivery locations")
    figure.suptitle(f"Measured runtime (average of {REPEATS} runs, each graph has its own scale)")
    figure.tight_layout()
    figure.savefig(filename)
    plt.close(figure)


def run_benchmarks():
    os.makedirs(RESULTS_FOLDER, exist_ok=True)
    print("Running performance tests, please wait...")
    results = measure()
    csv_file = os.path.join(RESULTS_FOLDER, "runtime_results.csv")
    chart_file = os.path.join(RESULTS_FOLDER, "runtime_chart.png")
    save_csv(results, csv_file)
    save_chart(results, chart_file)
    print("Saved:", csv_file)
    print("Saved:", chart_file)


if __name__ == "__main__":
    run_benchmarks()
