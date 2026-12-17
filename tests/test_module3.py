
import pytest

from algorithms.mlfq import schedule


def test_mlfq_basic_scheduling():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 5, "priority": 2},
        {"pid": "P2", "arrival_time": 0, "burst_time": 3, "priority": 1},
    ]

    result = schedule(processes, context_switch_cost=0)

    assert result["algorithm"] == "MLFQ"
    assert len(result["process_metrics"]) == 2

    for process in result["process_metrics"]:
        assert process["completion_time"] > 0
        assert process["turnaround_time"] >= 0
        assert process["waiting_time"] >= 0
        assert process["response_time"] >= 0


def test_mlfq_empty_processes():
    result = schedule([])

    assert result["algorithm"] == "MLFQ"
    assert result["timeline"] == []
    assert result["process_metrics"] == []
    assert result["context_switches"] == 0


def test_mlfq_processes_are_not_modified():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4, "priority": 1}
    ]

    original = [process.copy() for process in processes]

    schedule(processes, context_switch_cost=0)

    assert processes == original


def test_mlfq_context_switch_cost():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 1, "priority": 1},
        {"pid": "P2", "arrival_time": 0, "burst_time": 1, "priority": 2},
    ]

    result = schedule(processes, context_switch_cost=1)

    switches = [
        event for event in result["timeline"]
        if event["event"] == "context_switch"
    ]

    assert result["context_switches"] == 1
    assert len(switches) == 1
    assert switches[0]["end"] - switches[0]["start"] == 1


def test_mlfq_higher_priority_arrival():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 8, "priority": 1},
        {"pid": "P2", "arrival_time": 3, "burst_time": 1, "priority": 2},
    ]

    result = schedule(processes, context_switch_cost=0)

    p2_execution = next(
        event for event in result["timeline"]
        if event["pid"] == "P2"
    )

    p1_queue2_segments = [
        event for event in result["timeline"]
        if event["pid"] == "P1" and event["queue"] == 2
    ]

    assert p2_execution["start"] == 3
    assert p1_queue2_segments[0]["end"] == 3
    assert p1_queue2_segments[1]["start"] >= p2_execution["end"]


def test_mlfq_process_demoted_after_quantum():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 5, "priority": 1}
    ]

    result = schedule(processes, context_switch_cost=0)

    queues_used = [
        event["queue"]
        for event in result["timeline"]
        if event["pid"] == "P1"
    ]

    assert 1 in queues_used
    assert 2 in queues_used


def test_mlfq_aging_promotes_waiting_process():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 20, "priority": 1},
        {"pid": "P2", "arrival_time": 0, "burst_time": 2, "priority": 2},
    ]

    result = schedule(
        processes,
        context_switch_cost=0,
        aging_threshold=3
    )

    assert len(result["process_metrics"]) == 2
    assert all(
        p["completion_time"] is not None
        for p in result["process_metrics"]
    )


def test_mlfq_invalid_quantum():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4, "priority": 1}
    ]

    with pytest.raises(ValueError):
        schedule(processes, quantums=[2, 0, 8])


def test_mlfq_negative_context_switch_cost():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4, "priority": 1}
    ]

    with pytest.raises(ValueError):
        schedule(processes, context_switch_cost=-1)


def test_mlfq_duplicate_process_ids():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4, "priority": 1},
        {"pid": "P1", "arrival_time": 1, "burst_time": 3, "priority": 2},
    ]

    with pytest.raises(ValueError):
        schedule(processes)


def test_selected_process_keeps_turn_during_context_switch():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 1, "priority": 1},
        {"pid": "P2", "arrival_time": 0, "burst_time": 1, "priority": 1},
        {"pid": "P3", "arrival_time": 2, "burst_time": 1, "priority": 1},
    ]

    result = schedule(
        processes,
        context_switch_cost=2
    )

    executions = [
        event for event in result["timeline"]
        if event["event"] == "execution"
    ]

    assert executions[1]["pid"] == "P2"
    assert executions[1]["start"] == 3


def test_mlfq_rejects_invalid_quantums():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 5, "priority": 1}
    ]

    invalid_quantums = [
        [2.5, 4, 8],
        [0, 4, 8],
        [-1, 4, 8],
        [True, 4, 8],
    ]

    for quantums in invalid_quantums:
        with pytest.raises(ValueError):
            schedule(processes, quantums=quantums)


# Context-switch cost validation tests

@pytest.mark.parametrize("cost", [-1, 1.5, True, False, "2", None])
def test_mlfq_rejects_invalid_context_switch_cost(cost):
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4}
    ]

    with pytest.raises(ValueError):
        schedule(processes, context_switch_cost=cost)


def test_mlfq_accepts_zero_context_switch_cost():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 2}
    ]

    result = schedule(processes, context_switch_cost=0)

    assert result["context_switches"] == 0


# Aging threshold validation tests

@pytest.mark.parametrize(
    "threshold",
    [0, -1, 2.5, True, False, "10", None]
)
def test_mlfq_rejects_invalid_aging_threshold(threshold):
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4}
    ]

    with pytest.raises(ValueError):
        schedule(processes, aging_threshold=threshold)


def test_mlfq_accepts_positive_aging_threshold():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 2}
    ]

    result = schedule(
        processes,
        aging_threshold=5,
        context_switch_cost=0
    )

    assert len(result["process_metrics"]) == 1


# Process PID validation tests

@pytest.mark.parametrize(
    "pid",
    ["", "   ", 123, 1.5, True, None, [], {}]
)
def test_mlfq_rejects_invalid_pid(pid):
    processes = [
        {"pid": pid, "arrival_time": 0, "burst_time": 4}
    ]

    with pytest.raises(ValueError):
        schedule(processes)


def test_mlfq_rejects_missing_pid():
    processes = [
        {"arrival_time": 0, "burst_time": 4}
    ]

    with pytest.raises(ValueError):
        schedule(processes)


# Arrival-time validation tests

@pytest.mark.parametrize(
    "arrival_time",
    [-1, 1.5, True, False, "2", None]
)
def test_mlfq_rejects_invalid_arrival_time(arrival_time):
    processes = [
        {"pid": "P1", "arrival_time": arrival_time, "burst_time": 4}
    ]

    with pytest.raises(ValueError):
        schedule(processes)


# Burst-time validation tests

@pytest.mark.parametrize(
    "burst_time",
    [0, -1, 2.5, True, False, "4", None]
)
def test_mlfq_rejects_invalid_burst_time(burst_time):
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": burst_time}
    ]

    with pytest.raises(ValueError):
        schedule(processes)


# Process structure validation tests

def test_mlfq_rejects_missing_arrival_time():
    processes = [
        {"pid": "P1", "burst_time": 4}
    ]

    with pytest.raises(ValueError):
        schedule(processes)


def test_mlfq_rejects_missing_burst_time():
    processes = [
        {"pid": "P1", "arrival_time": 0}
    ]

    with pytest.raises(ValueError):
        schedule(processes)


@pytest.mark.parametrize("process", ["P1", 123, None, []])
def test_mlfq_rejects_invalid_process_record(process):
    with pytest.raises(ValueError):
        schedule([process])


def test_mlfq_rejects_invalid_process_collection():
    with pytest.raises(ValueError):
        schedule("not a process list")
