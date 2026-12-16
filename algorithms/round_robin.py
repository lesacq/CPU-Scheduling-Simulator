
from collections import deque
from algorithms.context_switch import add_context_switch


def _is_valid_integer(value):
    """Check that a value is an integer, excluding booleans."""
    return isinstance(value, int) and not isinstance(value, bool)


def round_robin(processes, time_quantum, context_switch_cost=0):
    """
    Simulate Round Robin CPU Scheduling with context-switch support.

    Args:
        processes: List of process dictionaries.
        time_quantum: Positive integer time allocated per turn.
        context_switch_cost: Non-negative integer switching overhead.

    Returns:
        Dictionary containing scheduling results.
    """

    # 1. Validate the process list
    if not isinstance(processes, list) or not processes:
        raise ValueError("Process list must be a non-empty list.")

    # 2. Validate scheduling parameters
    if not _is_valid_integer(time_quantum) or time_quantum <= 0:
        raise ValueError("Time quantum must be a positive integer.")

    if (
        not _is_valid_integer(context_switch_cost)
        or context_switch_cost < 0
    ):
        raise ValueError(
            "Context-switch cost must be a non-negative integer."
        )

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

        if not isinstance(pid, str) or not pid.strip():
            raise ValueError("Process ID must be a non-empty string.")

        if pid in process_ids:
            raise ValueError(f"Duplicate process ID: {pid}")

        process_ids.add(pid)

        if not _is_valid_integer(arrival_time) or arrival_time < 0:
            raise ValueError(
                f"Arrival time for {pid} must be a non-negative integer."
            )

        if not _is_valid_integer(burst_time) or burst_time <= 0:
            raise ValueError(
                f"Burst time for {pid} must be a positive integer."
            )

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

    # Tracks the last process that executed before the next dispatch.
    previous_pid = None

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

                # Returning from idle does not incur switching cost.
                previous_pid = None

            continue

        # Select and reserve the next process before context switching.
        current_process = ready_queue.popleft()

        # 7. Apply context-switch overhead when required
        current_time = add_context_switch(
            gantt_chart,
            previous_pid,
            current_process["pid"],
            current_time,
            context_switch_cost
        )

        # Add processes that arrived during context-switch overhead.
        # The selected process retains its dispatch turn.
        while (
            next_process < len(process_list)
            and process_list[next_process]["arrival_time"] <= current_time
        ):
            ready_queue.append(process_list[next_process])
            next_process += 1

        # Record the first actual execution time.
        if current_process["start_time"] is None:
            current_process["start_time"] = current_time

        # 8. Determine execution duration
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

        # Remember the process that just executed.
        previous_pid = current_process["pid"]

        # Check whether the process has completed
        if current_process["remaining_time"] == 0:
            current_process["completion_time"] = current_time

        else:
            # Return unfinished process to the back of the ready queue.
            ready_queue.append(current_process)

    # 9. Calculate process performance metrics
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

    # 10. Restore original input order
    results.sort(key=lambda p: p["original_index"])

    # Remove internal tracking information
    for process in results:
        del process["original_index"]

    # 11. Calculate average performance metrics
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

    # 12. Return the common scheduling output
    return {
        "algorithm": "Round Robin",
        "processes": results,
        "gantt_chart": gantt_chart,
        "average_waiting_time": average_waiting_time,
        "average_turnaround_time": average_turnaround_time,
        "average_response_time": average_response_time
    }
