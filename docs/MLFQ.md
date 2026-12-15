# Multilevel Feedback Queue (MLFQ) CPU Scheduling

## 1. Introduction

Multilevel Feedback Queue (MLFQ) is a CPU scheduling algorithm that divides processes into multiple priority queues. Each queue has a different priority level and time quantum.

The algorithm allows processes to move between queues depending on their CPU usage and waiting time. Its main objective is to improve responsiveness while ensuring that processes eventually receive CPU time.

## 2. Queue Structure

This implementation uses three queues:

- **Queue 1:** Highest priority, with a default time quantum of 2 time units.
- **Queue 2:** Medium priority, with a default time quantum of 4 time units.
- **Queue 3:** Lowest priority, with a default time quantum of 8 time units.

New processes enter Queue 1.

## 3. Scheduling Procedure

1. New processes are added to the highest-priority queue.
2. The scheduler selects a process from the highest-priority non-empty queue.
3. The selected process executes for its allocated time quantum or until it completes.
4. If a process uses its entire quantum without completing, it is moved to the next lower-priority queue.
5. A process executing in a lower-priority queue can be interrupted when a higher-priority process arrives.
6. The lowest-priority queue uses Round Robin scheduling.
7. Aging promotes processes that have waited too long, helping to prevent starvation.

## 4. Context-Switch Cost

A context switch occurs when the CPU changes from one process to another.

This implementation supports a configurable context-switch cost. When switching between different processes, the scheduler adds the specified overhead to the simulation timeline.

Context-switch overhead is included in the total elapsed time and therefore affects process waiting and turnaround times.

Initial dispatch and transitions from an idle CPU are not counted as context switches.

## 5. Configurable Parameters

The scheduling function accepts the following optional parameters:

| Parameter | Default | Description |
|---|---:|---|
| `quantums` | `[2, 4, 8]` | Time quantum for each queue |
| `context_switch_cost` | `1` | Time required for a context switch |
| `aging_threshold` | `10` | Waiting time before aging promotion |

Example:

```python
result = schedule(
    processes,
    quantums=[2, 4, 8],
    context_switch_cost=1,
    aging_threshold=10
)
```

## 6. Performance Metrics

The algorithm calculates the following metrics for each process:

- **Completion Time:** Time at which a process finishes execution.
- **Turnaround Time:** Total time between arrival and completion.
- **Waiting Time:** Total time spent waiting in the ready queues.
- **Response Time:** Time between arrival and the process's first execution.

The scheduler also calculates average waiting time, average turnaround time, and average response time.

## 7. Testing

The implementation is tested using pytest.

The tests cover:

- Basic MLFQ scheduling.
- Empty process lists.
- Protection against modifying original process data.
- Context-switch overhead.
- Higher-priority process arrivals.
- Process demotion after quantum expiration.
- Aging promotion.
- Invalid time quantum values.
- Negative context-switch costs.
- Duplicate process IDs.

## 8. Advantages

- Gives higher priority to interactive and short-running processes.
- Adapts process priority based on CPU usage.
- Reduces the likelihood of starvation through aging.
- Supports configurable time quantums and context-switch costs.
- Provides useful scheduling performance metrics.

## 9. Conclusion

The MLFQ scheduler provides a flexible approach to CPU scheduling by combining priority-based scheduling, Round Robin execution, process demotion, aging, and context-switch overhead. It demonstrates how an operating system can balance responsiveness and fairness when managing multiple processes.
