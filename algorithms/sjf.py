
def sjf(processes):
    """
    Shortest Job First (Non-preemptive) CPU Scheduling.

    Each process must contain:
    pid, arrival_time, burst_time.
    """

    # ==========================================
    # INPUT VALIDATION
    # ==========================================

    if not isinstance(processes, list):
        raise ValueError("Processes must be provided as a list.")

    seen_pids = set()

    for process in processes:

        if not isinstance(process, dict):
            raise ValueError("Each process must be a dictionary.")

        required_fields = ("pid", "arrival_time", "burst_time")

        if not all(key in process for key in required_fields):
            raise ValueError(
                "Each process must have pid, arrival_time and burst_time."
            )

        if not isinstance(process["pid"], str) or not process["pid"].strip():
            raise ValueError("Process ID must be a non-empty string.")

        if process["pid"] in seen_pids:
            raise ValueError("Process IDs must be unique.")

        seen_pids.add(process["pid"])

        if (
            not isinstance(process["arrival_time"], int)
            or isinstance(process["arrival_time"], bool)
        ):
            raise ValueError("Arrival time must be an integer.")

        if (
            not isinstance(process["burst_time"], int)
            or isinstance(process["burst_time"], bool)
        ):
            raise ValueError("Burst time must be an integer.")

        if process["arrival_time"] < 0:
            raise ValueError("Arrival time cannot be negative.")

        if process["burst_time"] <= 0:
            raise ValueError("Burst time must be greater than zero.")

    # ==========================================
    # SJF SCHEDULING ALGORITHM
    # ==========================================

    remaining = [p.copy() for p in processes]
    current_time = 0
    results = []
    gantt_chart = []

    while remaining:

        available = [
            p for p in remaining
            if p["arrival_time"] <= current_time
        ]

        if not available:
            next_arrival = min(
                p["arrival_time"] for p in remaining
            )

            gantt_chart.append({
                "pid": "IDLE",
                "start": current_time,
                "end": next_arrival
            })

            current_time = next_arrival
            continue

        process = min(
            available,
            key=lambda p: (
                p["burst_time"],
                p["arrival_time"],
                p["pid"]
            )
        )

        remaining.remove(process)

        pid = process["pid"]
        arrival = process["arrival_time"]
        burst = process["burst_time"]

        start_time = current_time
        completion_time = start_time + burst

        waiting_time = start_time - arrival
        turnaround_time = completion_time - arrival
        response_time = waiting_time

        results.append({
            "pid": pid,
            "arrival_time": arrival,
            "burst_time": burst,
            "start_time": start_time,
            "completion_time": completion_time,
            "waiting_time": waiting_time,
            "turnaround_time": turnaround_time,
            "response_time": response_time
        })

        gantt_chart.append({
            "pid": pid,
            "start": start_time,
            "end": completion_time
        })

        current_time = completion_time

    total = len(results)

    return {
        "algorithm": "SJF",
        "processes": results,
        "gantt_chart": gantt_chart,
        "average_waiting_time": (
            sum(p["waiting_time"] for p in results) / total
            if total else 0
        ),
        "average_turnaround_time": (
            sum(p["turnaround_time"] for p in results) / total
            if total else 0
        ),
        "average_response_time": (
            sum(p["response_time"] for p in results) / total
            if total else 0
        )
    }
