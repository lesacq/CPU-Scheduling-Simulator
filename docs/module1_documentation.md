# Module 1 Documentation: CPU Scheduling Algorithms

**Project:** CPU Scheduling Simulator  
**Course:** Operating Systems  
**Institution:** Valley View University  
**Module:** Module 1 – FCFS, SJF and SRTF

## 1. Introduction

Module 1 implements three fundamental CPU scheduling algorithms: First Come, First Served (FCFS), Shortest Job First (SJF), and Shortest Remaining Time First (SRTF).

CPU scheduling is an important function of an operating system. It determines which process receives CPU time and the order in which processes are executed.

The purpose of this module is to simulate how these algorithms schedule processes and calculate important performance metrics.

The module was implemented using Python.

## 2. Input Data

Each process contains three required attributes:

- **PID:** A unique identifier for the process.
- **Arrival Time:** The time at which the process enters the ready queue.
- **Burst Time:** The amount of CPU time required by the process.

Example input:

```python
processes = [
    {"pid": "P1", "arrival_time": 0, "burst_time": 5},
    {"pid": "P2", "arrival_time": 1, "burst_time": 3},
    {"pid": "P3", "arrival_time": 2, "burst_time": 2}
]
```

## 3. First Come, First Served (FCFS)

FCFS is a non-preemptive scheduling algorithm. Processes are executed in the order in which they arrive.

Once a process begins execution, it continues until its burst time is completed.

### How it works

1. Processes are sorted according to arrival time.
2. The earliest arriving process is selected.
3. The selected process executes until completion.
4. The scheduler moves to the next available process.
5. If no process has arrived, the CPU remains idle.

### Advantages

- Simple to implement.
- Easy to understand.
- Fair according to arrival order.

### Disadvantages

- Long processes can make shorter processes wait.
- Can result in high average waiting time.
- Does not prioritize shorter processes.

## 4. Shortest Job First (SJF)

SJF is a non-preemptive scheduling algorithm that selects the available process with the shortest burst time.

Once execution begins, the selected process runs until completion.

### How it works

1. Check which processes have arrived.
2. Select the available process with the shortest burst time.
3. Execute it until completion.
4. Repeat until all processes finish.
5. If no process is available, the CPU remains idle.

When burst times are equal, the algorithm uses arrival time and then process ID to break ties.

### Advantages

- Can reduce average waiting time.
- Gives shorter processes priority.
- Useful when burst times are known.

### Disadvantages

- Long processes may experience starvation.
- Burst times must be known or estimated.
- It does not interrupt a running process.

## 5. Shortest Remaining Time First (SRTF)

SRTF is the preemptive version of Shortest Job First.

It selects the process with the shortest remaining execution time. If a new process arrives with a shorter remaining time than the currently running process, the scheduler interrupts the current process and executes the new one.

### How it works

1. Check the processes that have arrived.
2. Select the process with the shortest remaining burst time.
3. Execute it for one time unit.
4. Check for newly arrived processes.
5. If another process has a shorter remaining time, switch to it.
6. Continue until all processes complete.

### Advantages

- Can reduce average waiting time.
- Responds to newly arriving short processes.
- Makes efficient use of shorter available jobs.

### Disadvantages

- More complex than FCFS and SJF.
- Frequent preemption can increase scheduling overhead.
- Long processes may experience starvation.

## 6. Performance Metrics

The simulator calculates four important scheduling metrics.

### Completion Time (CT)

The time at which a process finishes execution.

### Turnaround Time (TAT)

The total time between process arrival and completion.

**Formula:**

TAT = Completion Time − Arrival Time

### Waiting Time (WT)

The total time a process spends waiting in the ready queue.

**Formula:**

WT = Turnaround Time − Burst Time

### Response Time (RT)

The time between process arrival and its first CPU execution.

**Formula:**

RT = First Start Time − Arrival Time

### Average Metrics

The average waiting, turnaround and response times are calculated by adding the corresponding metric for all processes and dividing by the total number of processes.

## 7. Input Validation

The module includes input validation to prevent invalid process information from affecting the scheduling algorithms.

The validation checks include:

- The process input must be a list.
- Each process must be a dictionary.
- Each process must contain PID, arrival time and burst time.
- Process IDs must be non-empty and unique.
- Arrival times must be non-negative integers.
- Burst times must be positive integers.

Invalid input raises a `ValueError` with an explanatory message.

## 8. Testing and Results

Automated unit testing was performed using the Pytest framework.

The Module 1 test file is:

`tests/test_module1.py`

The tests cover:

- Normal FCFS scheduling.
- Empty process input.
- CPU idle time.
- Processes with the same arrival time.
- Negative arrival and burst times.
- Duplicate process IDs.
- Normal SJF scheduling.
- Selection of the shortest available process.
- Preservation of original input data.
- SRTF preemption.
- SRTF CPU idle time.
- Input validation.

**Test command:**

```powershell
pytest tests/test_module1.py -v
```

**Test result:**

20 tests passed successfully.

This indicates that the implemented Module 1 functions passed the current automated test suite.

## 9. Conclusion

Module 1 successfully implements FCFS, non-preemptive SJF and preemptive SRTF CPU scheduling algorithms using Python.

The module calculates completion time, waiting time, turnaround time and response time for each process. It also handles CPU idle periods and validates process input.

The implementation provides a foundation for comparing CPU scheduling algorithms and integrating the remaining modules into the complete CPU Scheduling Simulator.