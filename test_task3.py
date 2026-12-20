"""Проверки варианта 7. Запуск из корня проекта: python -m unittest test_task3."""
import unittest

import numpy as np

import solution as sol


class Task3Tests(unittest.TestCase):
    def test_derivatives(self):
        def delay(x):
            return 1 / (40*x[1] - x[0])

        for central in (False, True):
            grad = sol.gradient(delay, [360, 10], [1e-4, 1e-6], central)
            np.testing.assert_allclose(grad, [1/1600, -40/1600], rtol=3e-6)
        with self.assertRaises(ValueError):
            sol.partial(delay, [360, 10], 0, 0)

    def test_euler(self):
        q, c = sol.euler(360, 40, 0.75, 4, 3, 12, 0.001, 50)
        self.assertTrue(np.all(q == 3) and np.all(c == 12))
        for dt, stable in ((0.077, True), (0.081, False)):
            q, _ = sol.euler(360, 40, 0.75, 4, 3.01, 12, dt, 40)
            self.assertEqual(abs(q[40] - 3) < abs(q[20] - 3), stable)

    def test_repeated_crossings(self):
        for k, expected in ((7.5, False), (12, True)):
            _, c = sol.euler(360, 40, 0.75, k, 2.97, 12.0012, 0.0005, 1600)
            self.assertEqual(sol.has_oscillations(c, 12), expected)

    def test_resource_descent(self):
        exact = [9 + np.sqrt(18), 6 + np.sqrt(12)]
        for decreasing in (False, True):
            path = sol.resource_descent(decreasing)
            np.testing.assert_allclose(path[-1], exact, rtol=0, atol=3e-7)
            self.assertTrue(np.all(path > [9, 6]))
            self.assertTrue(np.all(np.diff(sol.resource_cost(path.T)) <= 1e-12))
        with self.assertRaises(ValueError):
            sol.resource_cost([9, 10])

    def test_fixed_resource(self):
        # Ищем минимум вдоль прямой независимо от формулы распределения.
        def increasing(c1):
            h = 1e-5
            return sol.resource_cost([c1+h, 22-c1-h]) > sol.resource_cost([c1-h, 22-c1+h])

        c1 = sol.bisect_threshold(increasing, 9.1, 15.9, 1e-8)
        self.assertAlmostEqual(c1, 9 + 7*3/(3 + np.sqrt(6)), places=6)

    def test_daily_cost(self):
        # Проверяем округлённые настройки из отчёта на двух сетках.
        with self.assertRaises(ValueError):
            sol.simulate_day(0.68, 57., 0.003, tau=0.01)
        for dt in (0.0025, 0.00125):
            before = sol.simulate_day(sol.U_START, sol.K_START, dt)
            after = sol.simulate_day(0.68, 57., dt)
            self.assertAlmostEqual(before[0], 17.531270, places=6)
            self.assertAlmostEqual(after[0], 17.531253, places=6)
            self.assertLess(after[0], before[0])
            self.assertLess(after[2], before[2])     # Пик очереди
            self.assertGreater(after[4], before[4])  # Пик ресурса
