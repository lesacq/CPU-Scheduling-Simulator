
from collections import deque
import math


def _is_valid_number(value):
    """Check that a value is a finite integer or float, excluding bool."""
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def round_robin(processes, time_quantum):
    """
    Simulate Round Robin CPU Scheduling.

    Args:
        processes: List of process dictionaries.
        time_quantum: Maximum CPU time allocated per turn.

    Returns:
        Dictionary containing scheduling results.
    """

    # 1. Validate the process list
    if not isinstance(processes, list) or not processes:
        raise ValueError("Process list must be a non-empty list.")

    # 2. Validate the time quantum
    if not _is_valid_number(time_quantum) or time_quantum <= 0:
        raise ValueError("Time quantum must be a positive finite number.")

    # 3. Prepare independent process records
    process_list = []
    process_ids = set()

    for index, process in enumerate(processes):

        if not isinstance(process, dict):
            raise ValueError("Each process must be a dictionary.")

        required_fields = ["pid", "arrival_time", "burst_time"]

        for field in required_fields:
            if field not in process:
                raise ValueError(f"Missing required field: {field}")

        pid = process["pid"]
        arrival_time = process["arrival_time"]
        burst_time = process["burst_time"]

        # Validate process ID
        if not isinstance(pid, str) or not pid.strip():
            raise ValueError("Process ID must be a non-empty string.")

        if pid in process_ids:
            raise ValueError(f"Duplicate process ID: {pid}")

        process_ids.add(pid)

        # Validate arrival time
        if not _is_valid_number(arrival_time) or arrival_time < 0:
            raise ValueError(
                f"Arrival time for {pid} must be a non-negative finite number."
            )

        # Validate burst time
        if not _is_valid_number(burst_time) or burst_time <= 0:
            raise ValueError(
                f"Burst time for {pid} must be a positive finite number."
            )

        # Copy the process to avoid modifying the original input
        new_process = process.copy()

        new_process["remaining_time"] = burst_time
        new_process["start_time"] = None
        new_process["completion_time"] = None
        new_process["original_index"] = index

        process_list.append(new_process)

    # 4. Sort processes by arrival time
    process_list.sort(key=lambda p: p["arrival_time"])

    # 5. Initialize scheduling variables
    ready_queue = deque()
    current_time = 0
    next_process = 0
    gantt_chart = []

    # 6. Main scheduling loop
    while ready_queue or next_process < len(process_list):

        # Add processes that have arrived
        while (
            next_process < len(process_list)
            and process_list[next_process]["arrival_time"] <= current_time
        ):
            ready_queue.append(process_list[next_process])
            next_process += 1

        # Handle CPU idle time
        if not ready_queue:

            next_arrival = process_list[next_process]["arrival_time"]

            if current_time < next_arrival:
                gantt_chart.append({
                    "pid": "IDLE",
                    "start": current_time,
                    "end": next_arrival
                })

                current_time = next_arrival

            continue

        # Select the next process
        current_process = ready_queue.popleft()

        # Record the first execution time
        if current_process["start_time"] is None:
            current_process["start_time"] = current_time

        # Determine execution duration
        execution_time = min(
            time_quantum,
            current_process["remaining_time"]
        )

        start = current_time
        current_time += execution_time

        # Update remaining execution time
        current_process["remaining_time"] -= execution_time

        # Record execution in the Gantt chart
        gantt_chart.append({
            "pid": current_process["pid"],
            "start": start,
            "end": current_time
        })

        # Add newly arrived processes to the ready queue
        while (
            next_process < len(process_list)
            and process_list[next_process]["arrival_time"] <= current_time
        ):
            ready_queue.append(process_list[next_process])
            next_process += 1

        # Check whether the process has completed
        if current_process["remaining_time"] == 0:

            current_process["completion_time"] = current_time

        else:
            ready_queue.append(current_process)

    # 7. Calculate process performance metrics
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

    # 8. Restore original input order
    results.sort(key=lambda p: p["original_index"])

    # Remove internal tracking information
    for process in results:
        del process["original_index"]

    # 9. Calculate average performance metrics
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

    # 10. Return the common scheduling output
    return {
        "algorithm": "Round Robin",
        "processes": results,
        "gantt_chart": gantt_chart,
        "average_waiting_time": average_waiting_time,
        "average_turnaround_time": average_turnaround_time,
        "average_response_time": average_response_time
    }
