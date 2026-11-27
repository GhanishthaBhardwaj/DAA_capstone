import csv
import os

from algorithms.dijkstra import build_graph, dijkstra, get_path
from algorithms.knapsack import knapsack
from algorithms.merge_sort import merge_sort
from algorithms.nearest_neighbor import nearest_neighbor

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
PARCELS_FILE = os.path.join(BASE_FOLDER, "data", "parcels.csv")
ROADS_FILE = os.path.join(BASE_FOLDER, "data", "roads.csv")
WAREHOUSE = "Warehouse"
DEFAULT_CAPACITY = 10
MAX_CAPACITY = 1000


def load_parcels(filename):
    parcels = []
    try:
        with open(filename, newline="") as file:
            for row in csv.DictReader(file):
                parcel = {
                    "parcel_id": row["parcel_id"].strip(),
                    "weight": int(row["weight"]),
                    "priority": int(row["priority"]),
                    "deadline": int(row["deadline"]),
                    "destination": row["destination"].strip(),
                }
                if parcel["weight"] <= 0 or parcel["priority"] < 0:
                    raise ValueError("weight or priority is out of range")
                parcels.append(parcel)
    except FileNotFoundError:
        print("File not found:", filename)
        return []
    except Exception as error:
        print("Invalid data in", filename, "-", error)
        return []
    return parcels


def load_graph(filename):
    roads = []
    try:
        with open(filename, newline="") as file:
            for row in csv.DictReader(file):
                roads.append((row["source"].strip(), row["destination"].strip(), int(row["distance"])))
        return build_graph(roads)
    except FileNotFoundError:
        print("File not found:", filename)
    except Exception as error:
        print("Invalid data in", filename, "-", error)
    return {}


def show_parcels(parcels):
    if not parcels:
        print("No parcel data available.")
        return
    print(f"{'ID':<8}{'Weight(kg)':<12}{'Priority':<10}{'Deadline':<10}{'Destination'}")
    for p in parcels:
        deadline = f"{p['deadline']}:00"
        print(f"{p['parcel_id']:<8}{p['weight']:<12}{p['priority']:<10}{deadline:<10}{p['destination']}")


def show_sorted_parcels(parcels):
    if parcels:
        print("Sorted by earliest deadline, then highest priority:")
    show_parcels(merge_sort(parcels))


def ask_capacity():
    text = input(f"Courier capacity in kg (press Enter for {DEFAULT_CAPACITY}): ").strip()
    if text == "":
        return DEFAULT_CAPACITY
    try:
        capacity = int(text)
    except ValueError:
        print("Capacity must be a whole number.")
        return None
    if capacity < 0 or capacity > MAX_CAPACITY:
        print(f"Capacity must be between 0 and {MAX_CAPACITY}.")
        return None
    return capacity


def print_dp_table(parcels, table, capacity):
    if capacity > 20:
        print("(DP table not printed because it is too wide for capacity above 20.)")
        return
    print("\nDP table (rows = parcels considered, columns = capacity in kg)")
    print(f"{'':<8}" + "".join(f"{w:>4}" for w in range(capacity + 1)))
    for i in range(len(table)):
        label = "none" if i == 0 else parcels[i - 1]["parcel_id"]
        print(f"{label:<8}" + "".join(f"{value:>4}" for value in table[i]))


def pack_parcels(parcels):
    if not parcels:
        print("No parcel data available.")
        return []
    capacity = ask_capacity()
    if capacity is None:
        return []
    selected, total_weight, total_priority, table = knapsack(parcels, capacity)
    print_dp_table(parcels, table, capacity)
    print("\nSelected parcels:")
    if selected:
        show_parcels(selected)
    else:
        print("None of the parcels fit.")
    print(f"Total weight: {total_weight} kg out of {capacity} kg")
    print(f"Total priority: {total_priority}")
    return selected


def find_location(graph, text):
    for location in graph:
        if location.lower() == text.lower():
            return location
    return None


def show_shortest_distances(graph):
    if not graph:
        print("No road data available.")
        return
    print("Locations:", ", ".join(graph))
    text = input(f"Start location (press Enter for {WAREHOUSE}): ").strip() or WAREHOUSE
    start = find_location(graph, text)
    if start is None:
        print("Unknown location.")
        return
    distances, previous = dijkstra(graph, start)
    print(f"\nShortest distances from {start}:")
    for location in graph:
        if location == start:
            continue
        if distances[location] == float("inf"):
            print(f"  {location:<10} not reachable")
        else:
            path = " -> ".join(get_path(previous, start, location))
            print(f"  {location:<10}{distances[location]:>4} km   {path}")


def show_delivery_route(graph, parcels, selected):
    if not graph:
        print("No road data available.")
        return
    if WAREHOUSE not in graph:
        print("The road data has no location called", WAREHOUSE)
        return
    locations = [location for location in graph if location != WAREHOUSE]
    if selected:
        answer = input("Visit only the destinations of the packed parcels? (y/n): ").strip().lower()
        if answer == "y":
            locations = [parcel["destination"] for parcel in selected]
    elif parcels:
        print("Tip: use option 3 first to plan a route only for packed parcels.")
    try:
        route, total_distance, road_path = nearest_neighbor(graph, locations, WAREHOUSE)
    except ValueError as error:
        print("Could not create the route.", error)
        return
    print("\nVisit order:", " -> ".join(route))
    print("Roads driven:", " -> ".join(road_path))
    print(f"Total distance: {total_distance} km")
    print("Note: Nearest Neighbor is an approximation, so a shorter route may exist.")


def run_performance_tests():
    try:
        import benchmark
        benchmark.run_benchmarks()
    except ImportError:
        print("Matplotlib is missing. Run: pip install -r requirements.txt")
    except PermissionError:
        print("Could not save results. Close the CSV or chart file and try again.")


def show_menu():
    print("\nSMART DELIVERY PLANNER\n")
    print("1. Display Parcels")
    print("2. Sort Parcels")
    print("3. Optimize Parcel Packing")
    print("4. Calculate Shortest Distances")
    print("5. Generate Delivery Route")
    print("6. Run Performance Tests")
    print("7. Exit")


def main():
    parcels = load_parcels(PARCELS_FILE)
    graph = load_graph(ROADS_FILE)
    selected = []
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()
        print()
        if choice == "1":
            show_parcels(parcels)
        elif choice == "2":
            show_sorted_parcels(parcels)
        elif choice == "3":
            selected = pack_parcels(parcels)
        elif choice == "4":
            show_shortest_distances(graph)
        elif choice == "5":
            show_delivery_route(graph, parcels, selected)
        elif choice == "6":
            run_performance_tests()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
