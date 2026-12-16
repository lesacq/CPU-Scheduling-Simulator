
def add_context_switch(timeline, from_pid, to_pid, current_time, cost):
    """
    Add a context-switch event when the CPU changes between
    two different processes.

    Returns the updated simulation time.
    """

    if cost < 0:
        raise ValueError("Context-switch cost cannot be negative.")

    # No switch is required for initial dispatch, idle dispatch,
    # same-process continuation, or zero cost.
    if from_pid is None or to_pid is None:
        return current_time

    if from_pid == to_pid or cost == 0:
        return current_time

    timeline.append({
        "pid": None,
        "start": current_time,
        "end": current_time + cost,
        "event": "context_switch"
    })

    return current_time + cost
