
import math


def _is_valid_number(value):
    """Check for a finite numeric value, excluding Boolean values."""
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def _is_valid_integer(value):
    """Check for a finite integer, excluding Boolean values."""
    return isinstance(value, int) and not isinstance(value, bool)


def priority_scheduling(processes, aging_interval):
    """
    Simulate Preemptive Priority Scheduling with Aging.

    Smaller priority numbers represent higher priorities.
    A waiting process improves its effective priority after
    accumulating enough waiting time.

    Args:
        processes: List of process dictionaries.
        aging_interval: Integer waiting time required to improve
                        priority by one level.

    Returns:
        Dictionary containing scheduling results.
    """

    # 1. Validate the process list
    if not isinstance(processes, list) or not processes:
        raise ValueError("Process list must be a non-empty list.")

    # 2. Validate aging interval
    if (
        not _is_valid_integer(aging_interval)
        or aging_interval <= 0
    ):
        raise ValueError(
            "Aging interval must be a positive integer."
        )

    # 3. Prepare independent process records
    process_list = []
    process_ids = set()

    for index, process in enumerate(processes):

        if not isinstance(process, dict):
            raise ValueError("Each process must be a dictionary.")

        required_fields = [
            "pid",
            "arrival_time",
            "burst_time",
            "priority"
        ]

        for field in required_fields:
            if field not in process:
                raise ValueError(f"Missing required field: {field}")

        pid = process["pid"]
        arrival_time = process["arrival_time"]
        burst_time = process["burst_time"]
        priority = process["priority"]

        # Validate process ID
        if not isinstance(pid, str) or not pid.strip():
            raise ValueError("Process ID must be a non-empty string.")

        if pid in process_ids:
            raise ValueError(f"Duplicate process ID: {pid}")

        process_ids.add(pid)

        # Validate arrival time
        if (
            not _is_valid_integer(arrival_time)
            or arrival_time < 0
        ):
            raise ValueError(
                f"Arrival time for {pid} must be a non-negative integer."
            )

        # Validate burst time
        if (
            not _is_valid_integer(burst_time)
            or burst_time <= 0
        ):
            raise ValueError(
                f"Burst time for {pid} must be a positive integer."
            )

        # Validate priority
        if not _is_valid_integer(priority):
            raise ValueError(
                f"Priority for {pid} must be an integer."
            )

        new_process = process.copy()

        new_process["remaining_time"] = burst_time
        new_process["waiting_time"] = 0
        new_process["start_time"] = None
        new_process["completion_time"] = None
        new_process["original_index"] = index

        process_list.append(new_process)

    # 4. Sort processes by arrival time
    process_list.sort(key=lambda p: p["arrival_time"])

    # 5. Initialize simulation variables
    current_time = 0
    gantt_chart = []
    completed_processes = 0

    # 6. Main scheduling loop
    while completed_processes < len(process_list):

        # Identify arrived and unfinished processes
        ready_queue = [
            process
            for process in process_list
            if (
                process["arrival_time"] <= current_time
                and process["remaining_time"] > 0
            )
        ]

        # Handle CPU idle time
        if not ready_queue:

            future_arrivals = [
                process["arrival_time"]
                for process in process_list
                if (
                    process["remaining_time"] > 0
                    and process["arrival_time"] > current_time
                )
            ]

            next_arrival = min(future_arrivals)

            gantt_chart.append({
                "pid": "IDLE",
                "start": current_time,
                "end": next_arrival
            })

            current_time = next_arrival
            continue

        # 7. Calculate effective priorities
        for process in ready_queue:

            process["effective_priority"] = max(
                0,
                process["priority"]
                - process["waiting_time"] // aging_interval
            )

        # 8. Select the highest-priority process
        selected_process = min(
            ready_queue,
            key=lambda p: (
                p["effective_priority"],
                p["arrival_time"],
                p["original_index"]
            )
        )

        # 9. Increase waiting time for other ready processes
        for process in ready_queue:

            if process is not selected_process:
                process["waiting_time"] += 1

        # 10. Record first execution time
        if selected_process["start_time"] is None:
            selected_process["start_time"] = current_time

        # 11. Record execution in Gantt chart
        if (
            gantt_chart
            and gantt_chart[-1]["pid"] == selected_process["pid"]
            and gantt_chart[-1]["end"] == current_time
        ):
            gantt_chart[-1]["end"] += 1

        else:
            gantt_chart.append({
                "pid": selected_process["pid"],
                "start": current_time,
                "end": current_time + 1
            })

        # 12. Execute for one time unit
        selected_process["remaining_time"] -= 1
        current_time += 1

        # 13. Check completion
        if selected_process["remaining_time"] == 0:

            selected_process["completion_time"] = current_time
            completed_processes += 1

    # 14. Calculate process performance metrics
    results = []

    for process in process_list:

        turnaround_time = (
            process["completion_time"] - process["arrival_time"]
        )

        waiting_time = (
            turnaround_time - process["burst_time"]
        )

        response_time = (
            process["start_time"] - process["arrival_time"]
        )

        results.append({
            "original_index": process["original_index"],
            "pid": process["pid"],
            "arrival_time": process["arrival_time"],
            "burst_time": process["burst_time"],
            "start_time": process["start_time"],
            "completion_time": process["completion_time"],
            "waiting_time": waiting_time,
            "turnaround_time": turnaround_time,
            "response_time": response_time
        })

    # 15. Restore original input order
    results.sort(key=lambda p: p["original_index"])

    # Remove internal tracking information
    for process in results:
        del process["original_index"]

    # 16. Calculate averages
    total_processes = len(results)

    average_waiting_time = sum(
        p["waiting_time"] for p in results
    ) / total_processes

    average_turnaround_time = sum(
        p["turnaround_time"] for p in results
    ) / total_processes

    average_response_time = sum(
        p["response_time"] for p in results
    ) / total_processes

    # 17. Return common scheduling output
    return {
        "algorithm": "Priority Scheduling with Aging",
        "processes": results,
        "gantt_chart": gantt_chart,
        "average_waiting_time": average_waiting_time,
        "average_turnaround_time": average_turnaround_time,
        "average_response_time": average_response_time
    }
