
import pytest

from algorithms.fcfs import fcfs
from algorithms.sjf import sjf
from algorithms.srtf import srtf


@pytest.fixture
def sample_processes():
    return [
        {"pid": "P1", "arrival_time": 0, "burst_time": 5},
        {"pid": "P2", "arrival_time": 1, "burst_time": 3},
        {"pid": "P3", "arrival_time": 2, "burst_time": 2},
    ]


# ==========================================
# FCFS TESTS
# ==========================================

def test_fcfs(sample_processes):
    result = fcfs(sample_processes)

    assert result["algorithm"] == "FCFS"
    assert result["average_waiting_time"] == pytest.approx(10 / 3)
    assert result["average_turnaround_time"] == pytest.approx(20 / 3)


def test_fcfs_empty_input():
    result = fcfs([])

    assert result["processes"] == []
    assert result["gantt_chart"] == []
    assert result["average_waiting_time"] == 0


def test_fcfs_cpu_idle_time():
    processes = [
        {"pid": "P1", "arrival_time": 3, "burst_time": 4},
        {"pid": "P2", "arrival_time": 5, "burst_time": 2},
    ]

    result = fcfs(processes)

    assert result["gantt_chart"] == [
        {"pid": "IDLE", "start": 0, "end": 3},
        {"pid": "P1", "start": 3, "end": 7},
        {"pid": "P2", "start": 7, "end": 9},
    ]


def test_fcfs_same_arrival_time():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4},
        {"pid": "P2", "arrival_time": 0, "burst_time": 3},
        {"pid": "P3", "arrival_time": 0, "burst_time": 2},
    ]

    result = fcfs(processes)

    assert [p["pid"] for p in result["processes"]] == [
        "P1", "P2", "P3"
    ]


def test_fcfs_negative_burst_time():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": -5}
    ]

    with pytest.raises(ValueError, match="Burst time"):
        fcfs(processes)


def test_fcfs_negative_arrival_time():
    processes = [
        {"pid": "P1", "arrival_time": -2, "burst_time": 5}
    ]

    with pytest.raises(ValueError, match="Arrival time"):
        fcfs(processes)


def test_fcfs_duplicate_pid():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4},
        {"pid": "P1", "arrival_time": 1, "burst_time": 3},
    ]

    with pytest.raises(ValueError, match="unique"):
        fcfs(processes)


# ==========================================
# SJF TESTS
# ==========================================

def test_sjf(sample_processes):
    result = sjf(sample_processes)

    assert result["algorithm"] == "SJF"
    assert [p["pid"] for p in result["processes"]] == [
        "P1", "P3", "P2"
    ]
    assert result["average_waiting_time"] == pytest.approx(3.0)


def test_sjf_cpu_idle_time():
    processes = [
        {"pid": "P1", "arrival_time": 3, "burst_time": 4},
        {"pid": "P2", "arrival_time": 5, "burst_time": 2},
    ]

    result = sjf(processes)

    assert result["gantt_chart"][0] == {
        "pid": "IDLE",
        "start": 0,
        "end": 3
    }


def test_sjf_selects_shortest_available_process():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 7},
        {"pid": "P2", "arrival_time": 2, "burst_time": 2},
        {"pid": "P3", "arrival_time": 2, "burst_time": 4},
    ]

    result = sjf(processes)

    assert [p["pid"] for p in result["processes"]] == [
        "P1", "P2", "P3"
    ]


def test_sjf_does_not_modify_original_input():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 5},
        {"pid": "P2", "arrival_time": 1, "burst_time": 2},
    ]

    original = [p.copy() for p in processes]

    sjf(processes)

    assert processes == original


def test_sjf_negative_burst_time():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": -5}
    ]

    with pytest.raises(ValueError, match="Burst time"):
        sjf(processes)


def test_sjf_negative_arrival_time():
    processes = [
        {"pid": "P1", "arrival_time": -2, "burst_time": 5}
    ]

    with pytest.raises(ValueError, match="Arrival time"):
        sjf(processes)


def test_sjf_duplicate_pid():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 4},
        {"pid": "P1", "arrival_time": 1, "burst_time": 3},
    ]

    with pytest.raises(ValueError, match="unique"):
        sjf(processes)


def test_sjf_missing_process_field():
    processes = [
        {"pid": "P1", "arrival_time": 0}
    ]

    with pytest.raises(ValueError, match="must have"):
        sjf(processes)


# ==========================================
# SRTF TESTS
# ==========================================

def test_srtf():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 8},
        {"pid": "P2", "arrival_time": 1, "burst_time": 4},
        {"pid": "P3", "arrival_time": 2, "burst_time": 2},
    ]

    result = srtf(processes)

    assert result["algorithm"] == "SRTF"
    assert result["average_waiting_time"] == pytest.approx(8 / 3)
    assert result["average_turnaround_time"] == pytest.approx(22 / 3)


def test_srtf_preemption():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 8},
        {"pid": "P2", "arrival_time": 1, "burst_time": 4},
    ]

    result = srtf(processes)

    assert result["gantt_chart"] == [
        {"pid": "P1", "start": 0, "end": 1},
        {"pid": "P2", "start": 1, "end": 5},
        {"pid": "P1", "start": 5, "end": 12},
    ]


def test_srtf_cpu_idle_time():
    processes = [
        {"pid": "P1", "arrival_time": 3, "burst_time": 4},
        {"pid": "P2", "arrival_time": 5, "burst_time": 2},
    ]

    result = srtf(processes)

    assert result["gantt_chart"][0] == {
        "pid": "IDLE",
        "start": 0,
        "end": 3
    }


def test_srtf_does_not_modify_original_input():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": 5},
        {"pid": "P2", "arrival_time": 1, "burst_time": 2},
    ]

    original = [p.copy() for p in processes]

    srtf(processes)

    assert processes == original


def test_srtf_negative_burst_time():
    processes = [
        {"pid": "P1", "arrival_time": 0, "burst_time": -5}
    ]

    with pytest.raises(ValueError, match="Burst time"):
        srtf(processes)
