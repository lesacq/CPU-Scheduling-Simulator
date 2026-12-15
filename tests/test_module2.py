
import unittest

from algorithms.round_robin import round_robin
from algorithms.priority import priority_scheduling


class TestRoundRobin(unittest.TestCase):

    def test_basic_round_robin(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 5},
            {"pid": "P2", "arrival_time": 1, "burst_time": 3},
            {"pid": "P3", "arrival_time": 2, "burst_time": 1}
        ]

        result = round_robin(processes, 2)

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "P1", "start": 0, "end": 2},
                {"pid": "P2", "start": 2, "end": 4},
                {"pid": "P3", "start": 4, "end": 5},
                {"pid": "P1", "start": 5, "end": 7},
                {"pid": "P2", "start": 7, "end": 8},
                {"pid": "P1", "start": 8, "end": 9}
            ]
        )

        self.assertAlmostEqual(
            result["average_waiting_time"], 10 / 3
        )

        self.assertAlmostEqual(
            result["average_turnaround_time"], 19 / 3
        )

        self.assertAlmostEqual(
            result["average_response_time"], 1
        )

    def test_cpu_idle_time(self):
        processes = [
            {"pid": "P1", "arrival_time": 3, "burst_time": 4},
            {"pid": "P2", "arrival_time": 10, "burst_time": 2}
        ]

        result = round_robin(processes, 2)

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "IDLE", "start": 0, "end": 3},
                {"pid": "P1", "start": 3, "end": 5},
                {"pid": "P1", "start": 5, "end": 7},
                {"pid": "IDLE", "start": 7, "end": 10},
                {"pid": "P2", "start": 10, "end": 12}
            ]
        )

    def test_invalid_time_quantum(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 4}
        ]

        invalid_values = [
            0, -1, True, float("nan"),
            float("inf"), "2", None
        ]

        for value in invalid_values:
            with self.subTest(time_quantum=value):
                with self.assertRaises(ValueError):
                    round_robin(processes, value)

    def test_float_time_quantum_rejected(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 5}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2.5)

    def test_float_arrival_time_rejected(self):
        processes = [
            {"pid": "P1", "arrival_time": 1.5, "burst_time": 5}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_float_burst_time_rejected(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 4.5}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)


    def test_empty_process_list(self):
        with self.assertRaises(ValueError):
            round_robin([], 2)

    def test_invalid_process_list(self):
        with self.assertRaises(ValueError):
            round_robin("P1", 2)

    def test_missing_required_field(self):
        processes = [
            {"pid": "P1", "arrival_time": 0}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_duplicate_process_ids(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 4},
            {"pid": "P1", "arrival_time": 1, "burst_time": 3}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_invalid_process_id(self):
        invalid_ids = ["", "   ", 123, None]

        for pid in invalid_ids:
            with self.subTest(pid=pid):
                processes = [
                    {
                        "pid": pid,
                        "arrival_time": 0,
                        "burst_time": 4
                    }
                ]

                with self.assertRaises(ValueError):
                    round_robin(processes, 2)

    def test_invalid_arrival_time(self):
        invalid_values = [
            -1, True, float("nan"),
            float("inf"), "0", None
        ]

        for value in invalid_values:
            with self.subTest(arrival_time=value):
                processes = [
                    {
                        "pid": "P1",
                        "arrival_time": value,
                        "burst_time": 4
                    }
                ]

                with self.assertRaises(ValueError):
                    round_robin(processes, 2)

    def test_invalid_burst_time(self):
        invalid_values = [
            0, -1, True, float("nan"),
            float("inf"), "4", None
        ]

        for value in invalid_values:
            with self.subTest(burst_time=value):
                processes = [
                    {
                        "pid": "P1",
                        "arrival_time": 0,
                        "burst_time": value
                    }
                ]

                with self.assertRaises(ValueError):
                    round_robin(processes, 2)

    def test_original_processes_are_not_modified(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 5},
            {"pid": "P2", "arrival_time": 1, "burst_time": 3}
        ]

        original = [process.copy() for process in processes]

        round_robin(processes, 2)

        self.assertEqual(processes, original)


class TestPriorityScheduling(unittest.TestCase):

    def test_priority_preemption(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 5,
                "priority": 3
            },
            {
                "pid": "P2",
                "arrival_time": 1,
                "burst_time": 2,
                "priority": 1
            }
        ]

        result = priority_scheduling(processes, 2)

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "P1", "start": 0, "end": 1},
                {"pid": "P2", "start": 1, "end": 3},
                {"pid": "P1", "start": 3, "end": 7}
            ]
        )

        self.assertAlmostEqual(
            result["average_waiting_time"], 1
        )

    def test_aging_changes_execution_order(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 8,
                "priority": 3
            },
            {
                "pid": "P2",
                "arrival_time": 1,
                "burst_time": 3,
                "priority": 5
            }
        ]

        result = priority_scheduling(processes, 2)

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "P1", "start": 0, "end": 7},
                {"pid": "P2", "start": 7, "end": 9},
                {"pid": "P1", "start": 9, "end": 10},
                {"pid": "P2", "start": 10, "end": 11}
            ]
        )

        self.assertEqual(
            result["processes"][0]["completion_time"], 10
        )

        self.assertEqual(
            result["processes"][1]["completion_time"], 11
        )

    def test_priority_cpu_idle_time(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 4,
                "burst_time": 3,
                "priority": 2
            }
        ]

        result = priority_scheduling(processes, 2)

        self.assertEqual(
            result["gantt_chart"][0],
            {"pid": "IDLE", "start": 0, "end": 4}
        )

    def test_invalid_aging_interval(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 4,
                "priority": 2
            }
        ]

        invalid_values = [
            0, -1, True, 2.5,
            float("nan"), float("inf"), "2", None
        ]

        for value in invalid_values:
            with self.subTest(aging_interval=value):
                with self.assertRaises(ValueError):
                    priority_scheduling(processes, value)

    def test_empty_process_list(self):
        with self.assertRaises(ValueError):
            priority_scheduling([], 2)

    def test_invalid_process_list(self):
        with self.assertRaises(ValueError):
            priority_scheduling("P1", 2)

    def test_missing_required_field(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 4
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(processes, 2)

    def test_duplicate_process_ids(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 4,
                "priority": 2
            },
            {
                "pid": "P1",
                "arrival_time": 1,
                "burst_time": 3,
                "priority": 1
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(processes, 2)

    def test_invalid_arrival_time(self):
        invalid_values = [
            -1, True, 1.5, float("nan"),
            float("inf"), "0", None
        ]

        for value in invalid_values:
            with self.subTest(arrival_time=value):
                processes = [
                    {
                        "pid": "P1",
                        "arrival_time": value,
                        "burst_time": 4,
                        "priority": 2
                    }
                ]

                with self.assertRaises(ValueError):
                    priority_scheduling(processes, 2)

    def test_invalid_burst_time(self):
        invalid_values = [
            0, -1, True, 2.5, float("nan"),
            float("inf"), "4", None
        ]

        for value in invalid_values:
            with self.subTest(burst_time=value):
                processes = [
                    {
                        "pid": "P1",
                        "arrival_time": 0,
                        "burst_time": value,
                        "priority": 2
                    }
                ]

                with self.assertRaises(ValueError):
                    priority_scheduling(processes, 2)

    def test_invalid_priority(self):
        invalid_values = [True, 2.5, "2", None]

        for value in invalid_values:
            with self.subTest(priority=value):
                processes = [
                    {
                        "pid": "P1",
                        "arrival_time": 0,
                        "burst_time": 4,
                        "priority": value
                    }
                ]

                with self.assertRaises(ValueError):
                    priority_scheduling(processes, 2)


if __name__ == "__main__":
    unittest.main()
