
import pytest

from algorithms.context_switch import add_context_switch


def test_switch_between_different_processes():
    timeline = []

    updated_time = add_context_switch(
        timeline, "P1", "P2", 5, 1
    )

    assert updated_time == 6
    assert timeline == [{
        "pid": None,
        "start": 5,
        "end": 6,
        "event": "context_switch"
    }]


def test_initial_dispatch_has_no_cost():
    timeline = []

    updated_time = add_context_switch(
        timeline, None, "P1", 0, 1
    )

    assert updated_time == 0
    assert timeline == []


def test_idle_to_process_has_no_cost():
    timeline = []

    updated_time = add_context_switch(
        timeline, None, "P2", 5, 1
    )

    assert updated_time == 5
    assert timeline == []


def test_same_process_has_no_cost():
    timeline = []

    updated_time = add_context_switch(
        timeline, "P1", "P1", 5, 1
    )

    assert updated_time == 5
    assert timeline == []


def test_zero_cost_adds_no_event():
    timeline = []

    updated_time = add_context_switch(
        timeline, "P1", "P2", 5, 0
    )

    assert updated_time == 5
    assert timeline == []


def test_negative_cost_raises_error():
    with pytest.raises(ValueError):
        add_context_switch([], "P1", "P2", 5, -1)
