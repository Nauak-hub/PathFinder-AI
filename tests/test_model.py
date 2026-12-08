import unittest
from dataclasses import FrozenInstanceError

from pathfinder.model import Grid, Position
from pathfinder.search import SearchAlgorithm, SearchResult, BFS, DFS, AStar
from main import render_grid


class TestPosition(unittest.TestCase):
    def test_equality_and_hash(self):
        self.assertEqual({Position(1, 2), Position(1, 2)}, {Position(1, 2)})
        self.assertNotEqual(Position(1, 2), Position(2, 1))

    def test_immutable(self):
        with self.assertRaises(FrozenInstanceError):
            Position(0, 0).row = 1


class TestGrid(unittest.TestCase):
    def setUp(self):
        self.grid = Grid(3, 4)

    def test_dimensions(self):
        self.assertEqual((self.grid.rows, self.grid.cols), (3, 4))
        for rows, cols in ((0, 4), (3, 0), (-1, 4)):
            with self.subTest(rows=rows, cols=cols), self.assertRaises(ValueError):
                Grid(rows, cols)

    def test_initial_state(self):
        self.assertIsNone(self.grid.start)
        self.assertIsNone(self.grid.goal)
        self.assertEqual(self.grid.obstacles, frozenset())

    def test_boundaries(self):
        self.assertTrue(self.grid.is_valid(Position(2, 3)))
        for point in (Position(-1, 0), Position(0, -1), Position(3, 0), Position(0, 4)):
            with self.subTest(point=point):
                self.assertFalse(self.grid.is_valid(point))

    def test_start_and_goal(self):
        self.grid.set_start(Position(0, 0))
        self.grid.set_goal(Position(2, 3))
        self.assertEqual(self.grid.start, Position(0, 0))
        self.assertEqual(self.grid.goal, Position(2, 3))

    def test_add_and_remove_obstacle(self):
        point = Position(1, 1)
        self.grid.add_obstacle(point)
        self.assertIn(point, self.grid.obstacles)
        self.assertFalse(self.grid.is_valid(point))
        self.grid.remove_obstacle(point)
        self.assertTrue(self.grid.is_valid(point))

    def test_obstacle_outside(self):
        with self.assertRaises(ValueError):
            self.grid.add_obstacle(Position(3, 0))

    def test_cannot_block_endpoints(self):
        self.grid.set_start(Position(0, 0))
        self.grid.set_goal(Position(2, 3))
        for point in (self.grid.start, self.grid.goal):
            with self.subTest(point=point), self.assertRaises(ValueError):
                self.grid.add_obstacle(point)
        self.assertFalse(self.grid.obstacles)

    def test_cannot_place_endpoints_on_obstacle_or_outside(self):
        self.grid.add_obstacle(Position(1, 1))
        for setter in (self.grid.set_start, self.grid.set_goal):
            for point in (Position(1, 1), Position(3, 0)):
                with self.subTest(setter=setter, point=point), self.assertRaises(ValueError):
                    setter(point)
        self.assertIsNone(self.grid.start)
        self.assertIsNone(self.grid.goal)

    def test_neighbors_center(self):
        self.assertEqual(set(self.grid.neighbors(Position(1, 1))),
                         {Position(0, 1), Position(2, 1), Position(1, 0), Position(1, 2)})

    def test_neighbors_corner_with_obstacle(self):
        self.grid.add_obstacle(Position(0, 1))
        self.assertEqual(self.grid.neighbors(Position(0, 0)), [Position(1, 0)])

    def test_neighbors_invalid(self):
        self.grid.add_obstacle(Position(1, 1))
        self.assertEqual(self.grid.neighbors(Position(1, 1)), [])
        self.assertEqual(self.grid.neighbors(Position(-1, 0)), [])

    def test_obstacles_read_only(self):
        point = Position(1, 1)
        snapshot = self.grid.obstacles
        self.grid.add_obstacle(point)
        self.assertNotIn(point, snapshot)
        with self.assertRaises(AttributeError):
            self.grid.obstacles.add(Position(0, 0))

    def test_same_start_and_goal(self):
        self.grid.set_start(Position(0, 0))
        self.grid.set_goal(Position(0, 0))
        self.assertEqual(self.grid.start, self.grid.goal)
        self.assertTrue(render_grid(self.grid).startswith("B "))


class TestContracts(unittest.TestCase):
    def test_abstract_contract(self):
        with self.assertRaises(TypeError):
            SearchAlgorithm()

    def test_algorithms_not_implemented(self):
        for algorithm in (BFS(), DFS(), AStar()):
            with self.subTest(algorithm=type(algorithm).__name__):
                self.assertIsInstance(algorithm, SearchAlgorithm)
                with self.assertRaises(NotImplementedError):
                    algorithm.search(Grid(2, 2))

    def test_search_result_container(self):
        path = [Position(0, 0), Position(0, 1)]
        result = SearchResult(True, path, 2, 1, 0.5)
        self.assertEqual((result.found, result.path, result.explored_count,
                          result.cost, result.elapsed_ms), (True, path, 2, 1, 0.5))

    def test_render_grid(self):
        grid = Grid(2, 3)
        grid.set_start(Position(0, 0))
        grid.set_goal(Position(1, 2))
        grid.add_obstacle(Position(0, 1))
        self.assertEqual(render_grid(grid), "S # .\n. . D")


if __name__ == "__main__":
    unittest.main()
