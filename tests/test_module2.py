
import unittest

from algorithms.round_robin import round_robin
from algorithms.priority import priority_scheduling


class TestRoundRobin(unittest.TestCase):

    def test_basic_round_robin(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 5},
            {"pid": "P2", "arrival_time": 0, "burst_time": 3}
        ]

        result = round_robin(processes, 2)

        self.assertEqual(result["algorithm"], "Round Robin")
        self.assertEqual(len(result["processes"]), 2)

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "P1", "start": 0, "end": 2},
                {"pid": "P2", "start": 2, "end": 4},
                {"pid": "P1", "start": 4, "end": 6},
                {"pid": "P2", "start": 6, "end": 7},
                {"pid": "P1", "start": 7, "end": 8}
            ]
        )

    def test_cpu_idle_time(self):
        processes = [
            {"pid": "P1", "arrival_time": 3, "burst_time": 2}
        ]

        result = round_robin(processes, 1)

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "IDLE", "start": 0, "end": 3},
                {"pid": "P1", "start": 3, "end": 4},
                {"pid": "P1", "start": 4, "end": 5}
            ]
        )

    def test_invalid_time_quantum(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 5}
        ]

        for quantum in [0, -1]:
            with self.subTest(quantum=quantum):
                with self.assertRaises(ValueError):
                    round_robin(processes, quantum)

    def test_empty_process_list(self):
        with self.assertRaises(ValueError):
            round_robin([], 2)

    def test_invalid_process_list(self):
        with self.assertRaises(ValueError):
            round_robin("invalid", 2)

    def test_missing_required_field(self):
        processes = [
            {"pid": "P1", "arrival_time": 0}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_duplicate_process_ids(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 3},
            {"pid": "P1", "arrival_time": 1, "burst_time": 2}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_invalid_process_id(self):
        processes = [
            {"pid": "", "arrival_time": 0, "burst_time": 3}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_invalid_arrival_time(self):
        processes = [
            {"pid": "P1", "arrival_time": -1, "burst_time": 3}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_invalid_burst_time(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 0}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_original_processes_are_not_modified(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 4},
            {"pid": "P2", "arrival_time": 1, "burst_time": 3}
        ]

        original = [process.copy() for process in processes]

        round_robin(processes, 2)

        self.assertEqual(processes, original)

    def test_float_time_quantum_rejected(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 3}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 1.5)

    def test_float_arrival_time_rejected(self):
        processes = [
            {"pid": "P1", "arrival_time": 1.5, "burst_time": 3}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_float_burst_time_rejected(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 2.5}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)

    def test_context_switch_between_processes(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 2},
            {"pid": "P2", "arrival_time": 0, "burst_time": 1}
        ]

        result = round_robin(
            processes,
            time_quantum=1,
            context_switch_cost=1
        )

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "P1", "start": 0, "end": 1},
                {
                    "pid": None,
                    "start": 1,
                    "end": 2,
                    "event": "context_switch"
                },
                {"pid": "P2", "start": 2, "end": 3},
                {
                    "pid": None,
                    "start": 3,
                    "end": 4,
                    "event": "context_switch"
                },
                {"pid": "P1", "start": 4, "end": 5}
            ]
        )

    def test_arrival_during_context_switch(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 1},
            {"pid": "P2", "arrival_time": 0, "burst_time": 2},
            {"pid": "P3", "arrival_time": 2, "burst_time": 1}
        ]

        result = round_robin(
            processes,
            time_quantum=1,
            context_switch_cost=2
        )

        execution_order = [
            event["pid"]
            for event in result["gantt_chart"]
            if event.get("event") != "context_switch"
            and event["pid"] != "IDLE"
        ]

        self.assertEqual(
            execution_order,
            ["P1", "P2", "P3", "P2"]
        )

        self.assertEqual(
            result["gantt_chart"][1],
            {
                "pid": None,
                "start": 1,
                "end": 3,
                "event": "context_switch"
            }
        )

    def test_invalid_context_switch_cost(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 2}
        ]

        with self.assertRaises(ValueError):
            round_robin(
                processes,
                time_quantum=1,
                context_switch_cost=-1
            )

    def test_zero_context_switch_cost(self):
        processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 2},
            {"pid": "P2", "arrival_time": 0, "burst_time": 1}
        ]

        result = round_robin(
            processes,
            time_quantum=1,
            context_switch_cost=0
        )

        context_switch_events = [
            event for event in result["gantt_chart"]
            if event.get("event") == "context_switch"
        ]

        self.assertEqual(context_switch_events, [])


class TestPriorityScheduling(unittest.TestCase):

    def test_priority_preemption(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 4,
                "priority": 3
            },
            {
                "pid": "P2",
                "arrival_time": 1,
                "burst_time": 2,
                "priority": 1
            }
        ]

        result = priority_scheduling(processes, 10)

        self.assertEqual(
            result["algorithm"],
            "Priority Scheduling with Aging"
        )

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "P1", "start": 0, "end": 1},
                {"pid": "P2", "start": 1, "end": 3},
                {"pid": "P1", "start": 3, "end": 6}
            ]
        )

    def test_aging_changes_execution_order(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 10,
                "priority": 1
            },
            {
                "pid": "P2",
                "arrival_time": 0,
                "burst_time": 2,
                "priority": 6
            }
        ]

        result = priority_scheduling(processes, 1)

        process_results = {
            process["pid"]: process
            for process in result["processes"]
        }

        self.assertLess(
            process_results["P2"]["start_time"],
            process_results["P1"]["completion_time"]
        )

    def test_priority_cpu_idle_time(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 3,
                "burst_time": 2,
                "priority": 1
            }
        ]

        result = priority_scheduling(processes, 2)

        self.assertEqual(
            result["gantt_chart"][0],
            {"pid": "IDLE", "start": 0, "end": 3}
        )

    def test_invalid_aging_interval(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 3,
                "priority": 1
            }
        ]

        for interval in [0, -1]:
            with self.subTest(interval=interval):
                with self.assertRaises(ValueError):
                    priority_scheduling(processes, interval)

    def test_empty_process_list(self):
        with self.assertRaises(ValueError):
            priority_scheduling([], 2)

    def test_invalid_process_list(self):
        with self.assertRaises(ValueError):
            priority_scheduling("invalid", 2)

    def test_missing_required_field(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 3
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(processes, 2)

    def test_duplicate_process_ids(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 3,
                "priority": 1
            },
            {
                "pid": "P1",
                "arrival_time": 1,
                "burst_time": 2,
                "priority": 2
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(processes, 2)

    def test_invalid_arrival_time(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": -1,
                "burst_time": 3,
                "priority": 1
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(processes, 2)

    def test_invalid_burst_time(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 0,
                "priority": 1
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(processes, 2)

    def test_invalid_priority(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 3,
                "priority": "high"
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(processes, 2)

    def test_priority_context_switch_between_processes(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 1,
                "priority": 1
            },
            {
                "pid": "P2",
                "arrival_time": 0,
                "burst_time": 1,
                "priority": 2
            }
        ]

        result = priority_scheduling(
            processes,
            aging_interval=100,
            context_switch_cost=1
        )

        self.assertEqual(
            result["gantt_chart"],
            [
                {"pid": "P1", "start": 0, "end": 1},
                {
                    "pid": None,
                    "start": 1,
                    "end": 2,
                    "event": "context_switch"
                },
                {"pid": "P2", "start": 2, "end": 3}
            ]
        )

    def test_priority_arrival_during_context_switch(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 1,
                "priority": 1
            },
            {
                "pid": "P2",
                "arrival_time": 0,
                "burst_time": 1,
                "priority": 2
            },
            {
                "pid": "P3",
                "arrival_time": 2,
                "burst_time": 1,
                "priority": 0
            }
        ]

        result = priority_scheduling(
            processes,
            aging_interval=100,
            context_switch_cost=2
        )

        execution_order = [
            event["pid"]
            for event in result["gantt_chart"]
            if event.get("event") != "context_switch"
            and event["pid"] != "IDLE"
        ]

        self.assertEqual(
            execution_order,
            ["P1", "P2", "P3"]
        )

        self.assertEqual(
            result["gantt_chart"][1],
            {
                "pid": None,
                "start": 1,
                "end": 3,
                "event": "context_switch"
            }
        )

    def test_priority_invalid_context_switch_cost(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 2,
                "priority": 1
            }
        ]

        with self.assertRaises(ValueError):
            priority_scheduling(
                processes,
                aging_interval=2,
                context_switch_cost=-1
            )

    def test_priority_zero_context_switch_cost(self):
        processes = [
            {
                "pid": "P1",
                "arrival_time": 0,
                "burst_time": 1,
                "priority": 1
            },
            {
                "pid": "P2",
                "arrival_time": 0,
                "burst_time": 1,
                "priority": 2
            }
        ]

        result = priority_scheduling(
            processes,
            aging_interval=100,
            context_switch_cost=0
        )

        context_switch_events = [
            event for event in result["gantt_chart"]
            if event.get("event") == "context_switch"
        ]

        self.assertEqual(context_switch_events, [])


if __name__ == "__main__":
    unittest.main()
