# CPU SCHEDULING SIMULATOR
# ALGORITHM DOCUMENTATION – MODULE 2

## 1. Introduction

Module 2 of the CPU Scheduling Simulator implements two CPU scheduling algorithms:

1. Round Robin (RR) Scheduling.
2. Preemptive Priority Scheduling with Aging.

These algorithms determine how processes are selected and allocated CPU execution time.

Round Robin uses a fixed time quantum to share CPU resources fairly among processes, while Preemptive Priority Scheduling selects processes based on their priority levels. The aging mechanism improves the effective priority of waiting processes to reduce the possibility of starvation.

Both algorithms follow the common interface established by the project team. They accept process information, simulate CPU execution, generate a Gantt chart, and calculate scheduling performance metrics.

Both implementations also support context-switch overhead through the shared context-switch utility developed by Module 3.

---

# 2. ROUND ROBIN SCHEDULING

## 2.1 Overview

Round Robin (RR) is a preemptive CPU scheduling algorithm in which each process receives a fixed amount of CPU execution time called a time quantum.

Processes are maintained in a First-In, First-Out (FIFO) ready queue. Each process is allowed to execute for a maximum duration equal to the specified time quantum.

If a process does not complete within its allocated time, it is moved to the back of the ready queue, allowing other waiting processes to execute.

This process continues until all processes have completed execution.

## 2.2 How the Algorithm Works

The Round Robin implementation follows these steps:

1. Receive the process list, time quantum, and optional context-switch cost.
2. Validate the input data and scheduling parameters.
3. Sort processes according to their arrival times.
4. Place arrived processes into the ready queue.
5. Select the process at the front of the queue.
6. Apply context-switch overhead when required.
7. Allocate CPU time up to the specified time quantum or until the process completes.
8. Add newly arrived processes to the ready queue.
9. If the selected process is unfinished, move it to the back of the ready queue.
10. Repeat until all processes have completed execution.
11. Calculate the scheduling performance metrics and generate the final results.

When no process is available for execution, the CPU is marked as `IDLE` until the next process arrives.

## 2.3 Function Definition

```python
def round_robin(processes, time_quantum, context_switch_cost=0):
```

### Parameters

- `processes`: A non-empty list of process dictionaries.
- `time_quantum`: A positive integer specifying the maximum CPU time allocated during each turn.
- `context_switch_cost`: A non-negative integer specifying the time required to switch between different processes. It defaults to `0`.

### Input Requirements

- Each process must have a unique, non-empty process ID.
- `arrival_time` must be a non-negative integer.
- `burst_time` must be a positive integer.
- Boolean and floating-point values are not accepted for integer time fields.
- The context-switch cost must be a non-negative integer.

## 2.4 Example Input

```python
processes = [
    {"pid": "P1", "arrival_time": 0, "burst_time": 5},
    {"pid": "P2", "arrival_time": 1, "burst_time": 3},
    {"pid": "P3", "arrival_time": 2, "burst_time": 1}
]

result = round_robin(
    processes,
    time_quantum=2,
    context_switch_cost=1
)
```

In this example, each process can execute for a maximum of two time units during each turn. A context-switch cost of one time unit is applied when the CPU changes from one process to another.

## 2.5 Context-Switch Handling

Round Robin uses the shared `add_context_switch()` utility from `algorithms/context_switch.py`.

A context switch is recorded when the CPU changes from one process to a different process and the context-switch cost is greater than zero.

The following situations do not incur context-switch overhead:

- Initial process dispatch.
- Dispatching a process after the CPU has been idle.
- Continuing execution of the same process.
- A context-switch cost of zero.

Context-switch events are recorded in the Gantt chart using the agreed event structure:

```python
{
    "pid": None,
    "start": 1,
    "end": 2,
    "event": "context_switch"
}
```

Processes that arrive during a context switch are added to the ready queue without replacing the process already selected for dispatch.

## 2.6 Advantages

- Provides fair CPU allocation among processes.
- Prevents one process from monopolising the CPU.
- Suitable for time-sharing and interactive systems.
- Provides reasonable response times when the time quantum is appropriately selected.

## 2.7 Disadvantages

- A very small time quantum can cause frequent context switching.
- A very large time quantum makes the algorithm behave more like First-Come, First-Served (FCFS).
- Performance depends significantly on the selected time quantum.
- Context-switch overhead can increase total execution time.

---

# 3. PREEMPTIVE PRIORITY SCHEDULING WITH AGING

## 3.1 Overview

Priority Scheduling is a CPU scheduling algorithm in which processes are assigned priority values. The CPU selects the process with the highest priority for execution.

In this implementation, a smaller numerical priority value represents a higher priority.

The algorithm is preemptive, meaning that a running process can be interrupted when another process becomes more important according to its effective priority.

To reduce starvation, the implementation uses an aging mechanism. Aging gradually improves the effective priority of processes waiting in the ready queue.

Priority Scheduling uses integer arrival times, burst times, priorities, aging intervals, and context-switch costs. Boolean and floating-point values are not accepted for these integer fields.

## 3.2 How the Algorithm Works

The implementation follows these steps:

1. Receive the process list, aging interval, and optional context-switch cost.
2. Validate the process information and scheduling parameters.
3. Identify processes that have arrived.
4. Calculate the effective priority of eligible waiting processes.
5. Select the process with the highest effective priority.
6. Apply context-switch overhead when required.
7. Execute the selected process for one simulation time unit.
8. Increase the waiting time of other eligible processes.
9. Recalculate effective priorities at the next scheduling decision.
10. Preempt the running process when another process obtains a higher effective priority.
11. Continue until all processes have completed execution.
12. Calculate scheduling performance metrics and generate the Gantt chart.

## 3.3 Aging Mechanism

Aging is used to prevent processes with lower initial priorities from waiting indefinitely.

The implementation improves a waiting process's effective priority according to its accumulated waiting time.

**Aging Formula**

The implementation uses the following formula to calculate effective priority:

```python
effective_priority = max(
    0,
    original_priority - (waiting_time // aging_interval)
)
```

Where:

- `original_priority` is the process's initial priority.
- `waiting_time` is the accumulated time the process has spent waiting.
- `aging_interval` is a positive integer that determines how frequently a waiting process gains priority.
- `//` represents integer division.

**How Aging Works:**

1. A process gains one priority level for every complete aging interval spent waiting.
2. A smaller numerical priority value represents a higher priority.
3. The effective priority cannot fall below zero.
4. Waiting time accumulates while a process is waiting and not executing.
5. The scheduler recalculates effective priorities at each scheduling decision.
6. This allows waiting processes to gradually gain priority and helps prevent starvation.

## 3.4 Function Definition

```python
def priority_scheduling(
    processes,
    aging_interval,
    context_switch_cost=0
):
```

### Parameters

- `processes`: A list of dictionaries containing process information, including an integer priority.
- `aging_interval`: A positive integer that determines the number of waiting time units required for a process to improve its effective priority by one level.
- `context_switch_cost`: A non-negative integer specifying the time required to switch between different processes. It defaults to `0`.

## 3.5 Implementation Details and Scheduling Rules

The implementation uses integer-based simulation time.

Arrival times, burst times, priorities, aging intervals, and context-switch costs must be integers. Boolean and floating-point values are not accepted for these fields.

The scheduler reevaluates process priorities at each simulation time unit.

When two or more processes have equal effective priorities:

1. The process with the earlier arrival time is preferred.
2. If arrival times are equal, the original input order determines the selection.

A process retains its accumulated waiting time when it is preempted. Its waiting time increases while it is waiting and not executing, including eligible waiting time during context-switch overhead.

The process selected for dispatch retains that dispatch turn while the context switch is taking place. Newly arriving processes are considered at the next scheduling decision.

These rules help ensure predictable scheduling behaviour and consistent priority calculations.

## 3.6 Context-Switch Handling

Priority Scheduling also uses the shared `add_context_switch()` utility from `algorithms/context_switch.py`.

A context switch is recorded when the CPU changes from one process to a different process and the configured cost is greater than zero.

The same rules used by Round Robin apply:

- No overhead for initial dispatch.
- No overhead when dispatching after CPU idle time.
- No overhead when the same process continues executing.
- No overhead when the context-switch cost is zero.

Context-switch events are included in the Gantt chart using the shared event structure.

## 3.7 Example Input

```python
processes = [
    {
        "pid": "P1",
        "arrival_time": 0,
        "burst_time": 8,
        "priority": 3
    },
    {
        "pid": "P2",
        "arrival_time": 1,
        "burst_time": 3,
        "priority": 5
    }
]

result = priority_scheduling(
    processes,
    aging_interval=2,
    context_switch_cost=1
)
```

In this example, P1 initially has a higher priority than P2 because its priority number is smaller.

However, P2's effective priority improves as it waits, allowing it to eventually receive CPU execution time.

## 3.8 Advantages

- Allows important processes to receive CPU attention earlier.
- Supports preemption when a higher-priority process becomes available.
- Aging reduces the possibility of process starvation.
- Provides flexible scheduling based on process importance.

## 3.9 Disadvantages

- Lower-priority processes may experience longer waiting times.
- Priority selection and recalculation introduce additional scheduling overhead.
- The effectiveness of aging depends on the selected aging interval.
- Context-switch overhead can increase total execution time.

---

# 4. COMMON INPUT AND OUTPUT SPECIFICATIONS

Both algorithms follow a shared interface to ensure compatibility with the other modules of the simulator.

## 4.1 Process Input Structure

Each process is represented using a Python dictionary.

```python
{
    "pid": "P1",
    "arrival_time": 0,
    "burst_time": 5,
    "priority": 2
}
```

| Field | Description |
|---|---|
| `pid` | Unique process identifier |
| `arrival_time` | Time at which the process arrives |
| `burst_time` | Total CPU execution time required |
| `priority` | Initial priority value; required for Priority Scheduling |

The priority field is not required by Round Robin.

## 4.2 Output Structure

Both algorithms return a dictionary containing:

- Algorithm name.
- Process execution details.
- Gantt chart.
- Average waiting time.
- Average turnaround time.
- Average response time.

The process execution details include:

- Process ID.
- Arrival time.
- Burst time.
- First start time.
- Completion time.
- Waiting time.
- Turnaround time.
- Response time.

The Gantt chart records process execution intervals, CPU idle intervals, and context-switch events.

An idle period is represented using the process identifier `IDLE`.

A context-switch event is represented using:

```python
{
    "pid": None,
    "start": 5,
    "end": 6,
    "event": "context_switch"
}
```

## 4.3 Scheduling Performance Metrics

### Waiting Time

The total time a process spends waiting before receiving CPU execution.

**Waiting Time = Turnaround Time - Burst Time**

This includes applicable context-switch overhead within the process's turnaround period.

### Turnaround Time

The total time from a process's arrival until its completion.

**Turnaround Time = Completion Time - Arrival Time**

### Response Time

The time between a process's arrival and its first CPU execution.

**Response Time = First Start Time - Arrival Time**

### Average Waiting Time

The sum of all process waiting times divided by the total number of completed processes.

### Average Turnaround Time

The sum of all process turnaround times divided by the total number of completed processes.

### Average Response Time

The sum of all process response times divided by the total number of completed processes.

---

# 5. INPUT VALIDATION AND ERROR HANDLING

Both algorithms include input validation to improve reliability and prevent invalid scheduling operations.

The implementations check for:

- Empty or invalid process lists.
- Missing required process fields.
- Duplicate process identifiers.
- Invalid or empty process identifiers.
- Negative or invalid arrival times.
- Zero, negative, or invalid burst times.
- Invalid scheduling parameters.
- Missing or invalid priority values in Priority Scheduling.
- Negative or invalid context-switch costs.

Invalid inputs raise a `ValueError` with an appropriate error message.

The implementations also preserve the original process data by working with copied process records.

---

# 6. SHARED CONTEXT-SWITCH UTILITY

The project uses a shared context-switch utility developed by Module 3.

**File:**

```text
algorithms/context_switch.py
```

**Function:**

```python
def add_context_switch(
    timeline,
    from_pid,
    to_pid,
    current_time,
    cost
):
```

The utility:

1. Checks whether the context-switch cost is valid.
2. Determines whether a context switch is necessary.
3. Adds a context-switch event to the timeline when required.
4. Returns the updated simulation time.

The utility does not add overhead for initial dispatch, idle dispatch, same-process continuation, or zero context-switch cost.

Both Round Robin and Priority Scheduling import and use this shared utility rather than implementing separate context-switch mechanisms.

This ensures consistent context-switch event formatting and behaviour across the scheduling algorithms.

---

# 7. UNIT TESTING

Module 2 includes automated unit tests written using Python's built-in `unittest` framework. The test cases are executed using `pytest`.

The test file is:

```text
tests/test_module2.py
```

The current test suite contains **33 test methods** covering Round Robin and Preemptive Priority Scheduling with Aging.

## 7.1 Round Robin Tests

The tests cover:

- Basic Round Robin scheduling.
- CPU idle-time handling.
- Invalid time quantum.
- Empty process list.
- Invalid process list.
- Missing required fields.
- Duplicate process identifiers.
- Invalid process identifiers.
- Invalid arrival times.
- Invalid burst times.
- Preservation of original process data.
- Rejection of floating-point time values.
- Context switching between processes.
- Process arrival during a context switch.
- Invalid context-switch cost.
- Zero context-switch cost.

## 7.2 Priority Scheduling Tests

The tests cover:

- Priority-based preemption.
- Aging and changes in execution order.
- CPU idle-time handling.
- Invalid aging interval.
- Empty process list.
- Invalid process list.
- Missing required fields.
- Duplicate process identifiers.
- Invalid arrival times.
- Invalid burst times.
- Invalid priority values.
- Context switching between processes.
- Process arrival during a context switch.
- Invalid context-switch cost.
- Zero context-switch cost.

## 7.3 Running the Tests

Execute the following command from the project root directory:

```powershell
python -m pytest tests/test_module2.py -v
```

This command uses pytest to discover and execute the unittest-style test cases in the Module 2 test file. The `-v` option displays the individual test results.

## 7.4 Test Results

The latest verified Module 2 test result is:

```text
33 passed
```

All 33 test methods passed successfully.

The reported total refers to test methods. Additional subtests within a test method are not counted as separate test methods.

# 8. IMPLEMENTATION STATUS AND INTEGRATION

The following Module 2 components have been implemented:

| Component | Status |
|---|---|
| Round Robin Scheduling | Implemented |
| Priority Scheduling with Aging | Implemented |
| Input validation | Implemented |
| Scheduling performance metrics | Implemented |
| Gantt chart generation | Implemented |
| Shared context-switch integration | Implemented |
| Round Robin context-switch tests | Passed |
| Priority context-switch tests | Passed |
| Module 2 unit tests | 33 passed |
| Algorithm documentation | Updated |

## 8.1 Source Files

The main Module 2 source files are:

```text
algorithms/
    round_robin.py
    priority.py
    context_switch.py

tests/
    test_module2.py
```

The shared `context_switch.py` utility is maintained by Module 3 and must not be independently modified by Module 2.

## 8.2 Remaining Project Work

Module 2's implementation and unit tests are complete at the current module-testing stage.

The remaining project-level work includes:

- Integration testing with Modules 1 and 3.
- Verification of compatibility across all scheduling algorithms.
- Full-project testing.
- Final documentation review.
- Final GitHub integration and project submission.

---

# 9. CONCLUSION

Module 2 implements two important CPU scheduling algorithms: Round Robin and Preemptive Priority Scheduling with Aging.

Round Robin provides fair CPU allocation through time-sharing, while Priority Scheduling gives preference to more important processes and uses aging to reduce starvation.

Both implementations follow the agreed project interface, calculate scheduling performance metrics, generate Gantt charts, validate input data, and support the shared context-switch utility developed by Module 3.

The Module 2 test suite contains 33 automated tests, all of which have passed.

The module is ready for full-project integration testing with the other scheduling modules.