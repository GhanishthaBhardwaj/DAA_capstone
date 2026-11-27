import unittest

from algorithms.dijkstra import build_graph, dijkstra, get_path
from algorithms.knapsack import knapsack
from algorithms.merge_sort import merge_sort
from algorithms.nearest_neighbor import nearest_neighbor


def parcel(parcel_id, weight=1, priority=1, deadline=10):
    return {"parcel_id": parcel_id, "weight": weight, "priority": priority, "deadline": deadline}


def ids(parcels):
    return [p["parcel_id"] for p in parcels]


class TestMergeSort(unittest.TestCase):

    def test_orders_by_deadline_then_priority(self):
        parcels = [parcel("X", priority=3, deadline=12), parcel("Y", priority=2, deadline=9),
                   parcel("Z", priority=8, deadline=12)]
        self.assertEqual(ids(merge_sort(parcels)), ["Y", "Z", "X"])
        self.assertEqual(ids(parcels), ["X", "Y", "Z"])

    def test_empty_list(self):
        self.assertEqual(merge_sort([]), [])


class TestKnapsack(unittest.TestCase):

    def setUp(self):
        self.parcels = [parcel("W", 1, 1), parcel("X", 3, 4), parcel("Y", 4, 5), parcel("Z", 5, 7)]

    def test_does_not_exceed_capacity(self):
        for capacity in range(14):
            selected, total_weight, _, _ = knapsack(self.parcels, capacity)
            self.assertLessEqual(total_weight, capacity)
            self.assertEqual(len(ids(selected)), len(set(ids(selected))))

    def test_known_optimal_answer(self):
        selected, total_weight, total_priority, _ = knapsack(self.parcels, 7)
        self.assertEqual(ids(selected), ["X", "Y"])
        self.assertEqual(total_weight, 7)
        self.assertEqual(total_priority, 9)

    def test_zero_capacity(self):
        self.assertEqual(knapsack(self.parcels, 0)[:3], ([], 0, 0))


class TestDijkstra(unittest.TestCase):

    def test_shortest_distances_and_path(self):
        graph = build_graph([("A", "B", 1), ("B", "C", 2), ("A", "C", 5)])
        distances, previous = dijkstra(graph, "A")
        self.assertEqual(distances, {"A": 0, "B": 1, "C": 3})
        self.assertEqual(get_path(previous, "A", "C"), ["A", "B", "C"])

    def test_unreachable_location(self):
        graph = build_graph([("A", "B", 1), ("C", "D", 1)])
        distances, previous = dijkstra(graph, "A")
        self.assertEqual(distances["C"], float("inf"))
        self.assertEqual(get_path(previous, "A", "C"), [])

    def test_negative_distance_rejected(self):
        with self.assertRaises(ValueError):
            build_graph([("A", "B", -1)])


class TestNearestNeighbor(unittest.TestCase):

    def setUp(self):
        self.graph = build_graph([("Warehouse", "A", 1), ("A", "B", 2), ("B", "C", 3)])

    def test_visits_every_location(self):
        route, total, _ = nearest_neighbor(self.graph, ["C", "A", "B"])
        self.assertEqual(route, ["Warehouse", "A", "B", "C", "Warehouse"])
        self.assertEqual(total, 12)

    def test_returns_to_start(self):
        route, _, road_path = nearest_neighbor(self.graph, ["C"])
        self.assertEqual(route, ["Warehouse", "C", "Warehouse"])
        self.assertEqual(road_path, ["Warehouse", "A", "B", "C", "B", "A", "Warehouse"])

    def test_unreachable_location(self):
        graph = build_graph([("Warehouse", "A", 1), ("C", "D", 1)])
        with self.assertRaises(ValueError):
            nearest_neighbor(graph, ["A", "C"])


if __name__ == "__main__":
    unittest.main()
