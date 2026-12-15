
def sjf(processes):
    """
    Shortest Job First (Non-preemptive) CPU Scheduling.
    """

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
