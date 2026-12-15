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


def test_fcfs(sample_processes):
    result = fcfs(sample_processes)

    assert result["algorithm"] == "FCFS"
    assert result["average_waiting_time"] == pytest.approx(10 / 3)
    assert result["average_turnaround_time"] == pytest.approx(20 / 3)


def test_sjf(sample_processes):
    result = sjf(sample_processes)

    assert result["algorithm"] == "SJF"
    assert [p["pid"] for p in result["processes"]] == ["P1", "P3", "P2"]
    assert result["average_waiting_time"] == pytest.approx(3.0)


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


def test_fcfs_empty_input():
    result = fcfs([])

    assert result["processes"] == []
    assert result["gantt_chart"] == []
    assert result["average_waiting_time"] == 0