# CPU SCHEDULING SIMULATOR
# ALGORITHM DOCUMENTATION – MODULE 2

## 1. Introduction

Module 2 of the CPU Scheduling Simulator implements two CPU scheduling algorithms:

1. Round Robin (RR) Scheduling.
2. Preemptive Priority Scheduling with Aging.

These algorithms determine how processes are selected and allocated CPU execution time.

Round Robin uses a fixed time quantum to share CPU resources fairly among processes, while Preemptive Priority Scheduling selects processes based on their priority levels. The aging mechanism improves the effective priority of waiting processes to reduce the possibility of starvation.

Both algorithms follow the common interface established by the project team. They accept process information, simulate CPU execution, generate a Gantt chart, and calculate scheduling performance metrics.

---

# 2. ROUND ROBIN SCHEDULING

## 2.1 Overview

Round Robin (RR) is a preemptive CPU scheduling algorithm in which each process receives a fixed amount of CPU execution time called a time quantum.

Processes are maintained in a First-In, First-Out (FIFO) ready queue. Each process is allowed to execute for a maximum duration equal to the specified time quantum.

If a process does not complete within its allocated time, it is moved to the back of the ready queue, allowing other waiting processes to execute.

This process continues until all processes have completed execution.

## 2.2 How the Algorithm Works

The Round Robin implementation follows these steps:

1. Receive the process list and the specified time quantum.
2. Validate the input data.
3. Sort processes according to their arrival times.
4. Place arrived processes into the ready queue.
5. Select the process at the front of the queue.
6. Allocate CPU time up to the specified time quantum or until the process completes.
7. Add newly arrived processes to the ready queue.
8. If the selected process is unfinished, move it to the back of the ready queue.
9. Repeat until all processes have completed execution.
10. Calculate the scheduling performance metrics and generate the final results.

When no process is available for execution, the CPU is marked as IDLE until the next process arrives.

## 2.3 Function Definition

```python
def round_robin(processes, time_quantum):
```

### Parameters

**Input Requirements:**
- `processes`: A non-empty list of process dictionaries.
- `time_quantum`: A positive integer.
- Each process must have a unique, non-empty process ID.
- `arrival_time`: A non-negative integer.
- `burst_time`: A positive integer.
- Boolean and floating-point values are not accepted for time fields.

## 2.4 Example Input

```python
processes = [
    {"pid": "P1", "arrival_time": 0, "burst_time": 5},
    {"pid": "P2", "arrival_time": 1, "burst_time": 3},
    {"pid": "P3", "arrival_time": 2, "burst_time": 1}
]

result = round_robin(processes, 2)
```

In this example, each process can execute for a maximum of two time units during each turn.

## 2.5 Advantages

- Provides fair CPU allocation among processes.
- Prevents one process from monopolising the CPU.
- Suitable for time-sharing and interactive systems.
- Provides reasonable response times when the time quantum is appropriately selected.

## 2.6 Disadvantages

- A very small time quantum can cause frequent context switching.
- A very large time quantum makes the algorithm behave more like First-Come, First-Served (FCFS).
- Performance depends significantly on the selected time quantum.

---

# 3. PREEMPTIVE PRIORITY SCHEDULING WITH AGING

## 3.1 Overview

Priority Scheduling is a CPU scheduling algorithm in which processes are assigned priority values. The CPU selects the process with the highest priority for execution.

In this implementation, a smaller numerical priority value represents a higher priority.

The algorithm is preemptive, meaning that a running process can be interrupted when another process becomes more important according to its effective priority.

To reduce starvation, the implementation uses an aging mechanism. Aging gradually improves the effective priority of processes waiting in the ready queue.

Priority Scheduling uses integer arrival times, burst times, priorities, and aging intervals. Boolean and floating-point values are not accepted for these fields.

## 3.2 How the Algorithm Works

The implementation follows these steps:

1. Receive the process list and aging interval.
2. Validate the process information and scheduling parameters.
3. Identify processes that have arrived.
4. Calculate the effective priority of eligible waiting processes.
5. Select the process with the highest effective priority.
6. Execute the selected process for one simulation time unit.
7. Increase the waiting time of other eligible processes.
8. Recalculate effective priorities at the next scheduling decision.
9. Preempt the running process when another process obtains a higher effective priority.
10. Continue until all processes have completed execution.
11. Calculate scheduling performance metrics and generate the Gantt chart.

## 3.3 Aging Mechanism

Aging is used to prevent processes with lower initial priorities from waiting indefinitely.

The implementation improves a waiting process's effective priority according to its accumulated waiting time.

**Aging Formula**

The implementation uses the following formula to calculate effective priority:

effective_priority = max(0, original_priority - (waiting_time // aging_interval))

Where:
- `original_priority` is the process's initial priority.
- `waiting_time` is the accumulated time the process has spent waiting in the ready queue.
- `aging_interval` is a positive integer that determines how frequently a waiting process gains priority.
- `//` represents integer division.

**How Aging Works:**

1. A process gains one priority level for every complete aging interval spent waiting.
2. A smaller numerical priority value represents a higher priority.
3. The effective priority cannot fall below zero.
4. Waiting time accumulates while a process is in the ready queue and is not running.
5. The scheduler recalculates effective priorities at each scheduling decision.
6. This allows waiting processes to gradually gain priority and helps prevent starvation.

## 3.4 Function Definition

```python
def priority_scheduling(processes, aging_interval):
```

### Parameters

- `processes`: A list of dictionaries containing process information, including an integer priority.
- `aging_interval`: A positive integer that determines the number of waiting time units required for a process to improve its effective priority by one level.

## 3.5 Implementation Details and Scheduling Rules

The implementation uses integer-based simulation time. Arrival times, burst times, priorities, and aging intervals must be integers; Boolean and floating-point values are not accepted.

The scheduler reevaluates process priorities at each simulation time unit.

When two or more processes have equal effective priorities:

1. The process with the earlier arrival time is preferred.
2. If arrival times are equal, the original input order determines the selection.

A process retains its accumulated waiting time when it is preempted. However, its waiting time only increases while it is waiting in the ready queue, not while it is executing.

These rules help ensure predictable scheduling behaviour and consistent priority calculations.

## 3.6 Example Input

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

result = priority_scheduling(processes, 2)
```

In this example, P1 initially has a higher priority than P2 because its priority number is smaller.

However, P2's effective priority improves as it waits, allowing it to eventually receive CPU execution time.

## 3.7 Advantages

- Allows important processes to receive CPU attention earlier.
- Supports preemption when a higher-priority process becomes available.
- Aging reduces the possibility of process starvation.
- Provides flexible scheduling based on process importance.

## 3.8 Disadvantages

- Lower-priority processes may experience longer waiting times.
- Priority selection and recalculation introduce additional scheduling overhead.
- The effectiveness of aging depends on the selected aging interval.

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

Both algorithms return a dictionary containing the following information:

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

The Gantt chart records process execution intervals and CPU idle intervals.

An idle period is represented using the process identifier `IDLE`.

## 4.3 Scheduling Performance Metrics

### Waiting Time

The total time a process spends waiting in the ready queue.

**Waiting Time = Turnaround Time − Burst Time**

### Turnaround Time

The total time from a process's arrival until its completion.

**Turnaround Time = Completion Time − Arrival Time**

### Response Time

The time between a process's arrival and its first CPU execution.

**Response Time = First Start Time − Arrival Time**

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

Invalid inputs raise a `ValueError` with an appropriate error message.

The implementations also preserve the original process data by working with copied process records.

---

# 6. UNIT TESTING

Module 2 includes automated unit tests implemented using Python's built-in `unittest` framework.

The test file is:

```text
tests/test_module2.py
```

The tests cover the following areas:

### Round Robin Tests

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

### Priority Scheduling Tests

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

## 6.1 Running the Tests

Execute the following command from the project root directory:

```powershell
python -m unittest tests.test_module2 -v
```

## 6.2 Test Results

The current Module 2 test suite contains 22 test methods.

The latest recorded test result was:

```text
Ran 22 tests in 0.004s

OK
```

All 22 tests passed successfully.

---

# 7. IMPLEMENTATION STATUS AND PENDING INTEGRATION

The Round Robin and Preemptive Priority Scheduling with Aging algorithms have been implemented and tested.

Their source files are:

```text
algorithms/
    round_robin.py
    priority.py

tests/
    test_module2.py
```

The implementation has been committed and pushed to the group's GitHub repository on the `module-2` branch.

### Pending Integration Work

Context-switch overhead has not yet been integrated into the two algorithms.

The group has agreed that a shared context-switch utility will be developed by Module 3 and used by all scheduling algorithms.

Once the shared utility is available, it will be integrated into Round Robin and Priority Scheduling with Aging.

Full integration testing will follow after the three modules have been combined.

---

# 8. CONCLUSION

Module 2 implements two important CPU scheduling algorithms: Round Robin and Preemptive Priority Scheduling with Aging.

Round Robin provides fair CPU allocation through time-sharing, while Priority Scheduling gives preference to more important processes and uses aging to reduce starvation.

Both implementations follow the agreed project interface, calculate scheduling performance metrics, generate Gantt charts, validate input data, and have passed their current unit tests.

The remaining work involves integrating the shared context-switch utility and conducting final integration tests with the other project modules.