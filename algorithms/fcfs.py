
def fcfs(processes):
    """
    First Come, First Served CPU Scheduling.

    Each process must contain:
    pid, arrival_time, burst_time.
    """

    # Sort processes by arrival time
    ordered_processes = sorted(
        processes,
        key=lambda process: (process["arrival_time"], process["pid"])
    )

    current_time = 0
    results = []
    gantt_chart = []

    for process in ordered_processes:
        pid = process["pid"]
        arrival = process["arrival_time"]
        burst = process["burst_time"]

        # CPU remains idle if no process has arrived
        if current_time < arrival:
            gantt_chart.append({
                "pid": "IDLE",
                "start": current_time,
                "end": arrival
            })
            current_time = arrival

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
        "algorithm": "FCFS",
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
