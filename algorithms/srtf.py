
def srtf(processes):
    """
    Shortest Remaining Time First CPU Scheduling.
    """

    # INPUT VALIDATION
    if not isinstance(processes, list):
        raise ValueError("Processes must be provided as a list.")

    seen_pids = set()

    for process in processes:
        if not isinstance(process, dict):
            raise ValueError("Each process must be a dictionary.")

        if not all(key in process for key in ("pid", "arrival_time", "burst_time")):
            raise ValueError(
                "Each process must have pid, arrival_time and burst_time."
            )

        if not isinstance(process["pid"], str) or not process["pid"].strip():
            raise ValueError("Process ID must be a non-empty string.")

        if process["pid"] in seen_pids:
            raise ValueError("Process IDs must be unique.")

        seen_pids.add(process["pid"])

        if not isinstance(process["arrival_time"], int) or isinstance(process["arrival_time"], bool):
            raise ValueError("Arrival time must be an integer.")

        if not isinstance(process["burst_time"], int) or isinstance(process["burst_time"], bool):
            raise ValueError("Burst time must be an integer.")

        if process["arrival_time"] < 0:
            raise ValueError("Arrival time cannot be negative.")

        if process["burst_time"] <= 0:
            raise ValueError("Burst time must be greater than zero.")

    # SRTF SCHEDULING
    remaining = {p["pid"]: p["burst_time"] for p in processes}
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

    # CALCULATE METRICS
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
