def srtf(processes):
    """Shortest Remaining Time First CPU Scheduling."""

    remaining = {p["pid"]: p["burst_time"] for p in processes}
    process_data = {p["pid"]: p.copy() for p in processes}
    first_start = {}
    completion = {}
    gantt_chart = []

    current_time = 0

    while len(completion) < len(processes):
        available = [
            p for p in processes
            if p["arrival_time"] <= current_time
            and remaining[p["pid"]] > 0
        ]

        if not available:
            next_arrival = min(
                p["arrival_time"] for p in processes
                if remaining[p["pid"]] > 0
            )
            if current_time < next_arrival:
                gantt_chart.append({
                    "pid": "IDLE",
                    "start": current_time,
                    "end": next_arrival
                })
            current_time = next_arrival
            continue

        selected = min(
            available,
            key=lambda p: (
                remaining[p["pid"]],
                p["arrival_time"],
                p["pid"]
            )
        )

        pid = selected["pid"]

        if pid not in first_start:
            first_start[pid] = current_time

        if gantt_chart and gantt_chart[-1]["pid"] == pid:
            gantt_chart[-1]["end"] = current_time + 1
        else:
            gantt_chart.append({
                "pid": pid,
                "start": current_time,
                "end": current_time + 1
            })

        remaining[pid] -= 1
        current_time += 1

        if remaining[pid] == 0:
            completion[pid] = current_time

    results = []

    for p in processes:
        pid = p["pid"]
        arrival = p["arrival_time"]
        burst = p["burst_time"]
        turnaround = completion[pid] - arrival
        waiting = turnaround - burst
        response = first_start[pid] - arrival

        results.append({
            "pid": pid,
            "arrival_time": arrival,
            "burst_time": burst,
            "start_time": first_start[pid],
            "completion_time": completion[pid],
            "waiting_time": waiting,
            "turnaround_time": turnaround,
            "response_time": response
        })

    total = len(results)

    return {
        "algorithm": "SRTF",
        "processes": results,
        "gantt_chart": gantt_chart,
        "average_waiting_time": sum(
            p["waiting_time"] for p in results
        ) / total if total else 0,
        "average_turnaround_time": sum(
            p["turnaround_time"] for p in results
        ) / total if total else 0,
        "average_response_time": sum(
            p["response_time"] for p in results
        ) / total if total else 0
    }