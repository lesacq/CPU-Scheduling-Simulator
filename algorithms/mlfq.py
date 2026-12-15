
from collections import deque


def schedule(processes, **kwargs):
    """
    Preemptive Multilevel Feedback Queue (MLFQ) CPU scheduler.

    Rules:
    - New processes enter the highest-priority queue.
    - Processes are demoted when they use their full quantum.
    - Higher-priority arrivals can preempt lower-priority processes.
    - Aging promotes waiting processes to the highest-priority queue.
    - Context-switch overhead is included in the timeline.
    """

    quantums = kwargs.get("quantums", [2, 4, 8])
    context_cost = kwargs.get("context_switch_cost", 1)
    aging_threshold = kwargs.get("aging_threshold", 10)

    # Validate configuration.
    if not quantums or any(
        not isinstance(q, (int, float)) or q <= 0
        for q in quantums
    ):
        raise ValueError("All queue quantums must be positive.")

    if context_cost < 0:
        raise ValueError("Context-switch cost cannot be negative.")

    if aging_threshold <= 0:
        raise ValueError("Aging threshold must be positive.")

    if not processes:
        return {
            "algorithm": "MLFQ",
            "timeline": [],
            "process_metrics": [],
            "averages": {
                "waiting_time": 0,
                "turnaround_time": 0,
                "response_time": 0
            },
            "context_switches": 0
        }

    # Create independent working copies of the processes.
    jobs = []
    seen_pids = set()

    for item in processes:
        if item["pid"] in seen_pids:
            raise ValueError("Process IDs must be unique.")

        if item["arrival_time"] < 0 or item["burst_time"] <= 0:
            raise ValueError(
                "Arrival time must be non-negative and burst time positive."
            )

        seen_pids.add(item["pid"])

        jobs.append({
            **item,
            "remaining": item["burst_time"],
            "level": 0,
            "quantum_remaining": quantums[0],
            "first_execution": None,
            "completion": None,
            "ready_since": item["arrival_time"]
        })

    jobs.sort(key=lambda p: p["arrival_time"])

    # Create one ready queue for each priority level.
    queues = [deque() for _ in quantums]

    timeline = []
    current_time = 0
    arrival_index = 0
    completed = 0
    context_switches = 0

    running_process = None
    previous_pid = None

    def add_arrivals():
        """Add newly arrived processes to Queue 1."""
        nonlocal arrival_index

        while (
            arrival_index < len(jobs)
            and jobs[arrival_index]["arrival_time"] <= current_time
        ):
            process = jobs[arrival_index]
            process["ready_since"] = current_time
            queues[0].append(process)
            arrival_index += 1

    def apply_aging():
        """Promote processes that have waited too long."""
        for level in range(1, len(queues)):
            for process in list(queues[level]):
                waiting_time = current_time - process["ready_since"]

                if waiting_time >= aging_threshold:
                    queues[level].remove(process)

                    process["level"] = 0
                    process["quantum_remaining"] = quantums[0]
                    process["ready_since"] = current_time

                    queues[0].append(process)

    def highest_queue():
        """Return the highest-priority non-empty queue."""
        for level, queue in enumerate(queues):
            if queue:
                return level

        return None

    def record_execution(process, start, end):
        """Record execution and combine adjacent segments."""
        if (
            timeline
            and timeline[-1]["event"] == "execution"
            and timeline[-1]["pid"] == process["pid"]
            and timeline[-1]["queue"] == process["level"] + 1
            and timeline[-1]["end"] == start
        ):
            timeline[-1]["end"] = end
        else:
            timeline.append({
                "pid": process["pid"],
                "start": start,
                "end": end,
                "event": "execution",
                "queue": process["level"] + 1
            })

    # Main scheduling loop.
    while completed < len(jobs):

        add_arrivals()
        apply_aging()

        # Check whether a higher-priority queue should preempt
        # the currently running process.
        if running_process is not None:
            higher_level = highest_queue()

            if (
                higher_level is not None
                and higher_level < running_process["level"]
            ):
                running_process["ready_since"] = current_time

                # Preserve its remaining quantum.
                queues[running_process["level"]].appendleft(
                    running_process
                )

                previous_pid = running_process["pid"]
                running_process = None

        # Select a process if the CPU is not currently running one.
        if running_process is None:

            level = highest_queue()

            # No process is ready: advance to the next arrival.
            if level is None:
                if arrival_index < len(jobs):
                    current_time = max(
                        current_time,
                        jobs[arrival_index]["arrival_time"]
                    )

                    # An idle CPU does not incur a context switch.
                    previous_pid = None
                    continue

                break

            candidate = queues[level][0]

            # Charge context-switch cost when moving from one
            # process to a different process.
            if (
                previous_pid is not None
                and previous_pid != candidate["pid"]
                and context_cost > 0
            ):
                switch_start = current_time

                current_time += context_cost

                # Account for arrivals and aging during the switch.
                add_arrivals()
                apply_aging()

                # Re-select the highest-priority ready process.
                level = highest_queue()
                candidate = queues[level][0]

                timeline.append({
                    "pid": None,
                    "start": switch_start,
                    "end": current_time,
                    "event": "context_switch",
                    "from_pid": previous_pid,
                    "to_pid": candidate["pid"]
                })

                context_switches += 1

            # Remove the selected process from its ready queue.
            level = highest_queue()
            running_process = queues[level].popleft()

            if running_process["first_execution"] is None:
                running_process["first_execution"] = current_time

        # Execute the selected process for one time unit.
        process = running_process
        start_time = current_time

        current_time += 1
        process["remaining"] -= 1
        process["quantum_remaining"] -= 1

        record_execution(process, start_time, current_time)

        add_arrivals()
        apply_aging()

        # Check whether the process has completed.
        if process["remaining"] == 0:
            process["completion"] = current_time
            completed += 1

            previous_pid = process["pid"]
            running_process = None

        # Check whether the process has exhausted its quantum.
        elif process["quantum_remaining"] == 0:

            # Move it down one queue, unless already in the last queue.
            process["level"] = min(
                process["level"] + 1,
                len(quantums) - 1
            )

            process["quantum_remaining"] = quantums[process["level"]]
            process["ready_since"] = current_time

            queues[process["level"]].append(process)

            previous_pid = process["pid"]
            running_process = None

        # Check for higher-priority arrivals after this time unit.
        elif (
            highest_queue() is not None
            and highest_queue() < process["level"]
        ):
            process["ready_since"] = current_time

            # Return the interrupted process to the front
            # of its current queue, preserving its quantum.
            queues[process["level"]].appendleft(process)

            previous_pid = process["pid"]
            running_process = None

    # Calculate performance metrics.
    process_metrics = []

    for process in jobs:
        turnaround = (
            process["completion"] - process["arrival_time"]
        )

        waiting = turnaround - process["burst_time"]

        response = (
            process["first_execution"] - process["arrival_time"]
        )

        process_metrics.append({
            "pid": process["pid"],
            "completion_time": process["completion"],
            "turnaround_time": turnaround,
            "waiting_time": waiting,
            "response_time": response
        })

    count = len(process_metrics)

    averages = {
        "waiting_time": sum(
            p["waiting_time"] for p in process_metrics
        ) / count,

        "turnaround_time": sum(
            p["turnaround_time"] for p in process_metrics
        ) / count,

        "response_time": sum(
            p["response_time"] for p in process_metrics
        ) / count
    }

    return {
        "algorithm": "MLFQ",
        "timeline": timeline,
        "process_metrics": process_metrics,
        "averages": averages,
        "context_switches": context_switches
    }
