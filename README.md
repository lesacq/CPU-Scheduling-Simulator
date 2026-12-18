# CPU Scheduling Simulator

**Operating Systems Group Semester Project**  
Valley View University | Fall 2026

## 1. Project Overview

The CPU Scheduling Simulator is a Python-based application developed to demonstrate and compare different CPU scheduling algorithms used in operating systems.

The application allows users to enter processes manually or upload process data using CSV or JSON files. It simulates CPU scheduling, displays Gantt charts, calculates scheduling performance metrics, and compares the performance of different algorithms.

The project is designed to provide a practical understanding of how CPU scheduling algorithms manage processes and allocate CPU time.

## 2. Project Objectives

- Implement major CPU scheduling algorithms.
- Simulate process execution and scheduling decisions.
- Visualize scheduling results using Gantt charts.
- Calculate waiting time, turnaround time, and response time.
- Compare the performance of different scheduling algorithms.
- Demonstrate the effects of scheduling parameters such as time quantum, priority aging, and context-switch cost.

## 3. Scheduling Algorithms

The simulator implements six CPU scheduling algorithms:

| Algorithm | Description |
|---|---|
| FCFS | First Come First Served; processes execute in arrival order. |
| SJF | Shortest Job First; selects the available process with the shortest burst time. |
| SRTF | Shortest Remaining Time First; preempts the running process when a shorter remaining job becomes available. |
| Round Robin | Allocates CPU time using a configurable time quantum. |
| Priority Scheduling | Schedules processes according to priority, with aging to prevent indefinite starvation. |
| MLFQ | Multilevel Feedback Queue; uses multiple priority queues and configurable time quantums. |

## 4. Technologies Used

- **Programming Language:** Python
- **User Interface:** Streamlit
- **Data Processing:** Pandas
- **Visualization:** Matplotlib
- **Testing:** Pytest
- **Version Control:** Git and GitHub

## 5. Project Features

- Interactive Streamlit dashboard.
- Manual process entry.
- CSV and JSON process-file upload.
- Six CPU scheduling algorithms.
- Configurable scheduling parameters.
- Gantt chart visualization.
- Display of individual process performance metrics.
- Performance comparison table.
- Bar charts comparing scheduling algorithms.
- Sample datasets for testing.
- Automated unit tests.

## 6. Project Structure

```text
CPU_Scheduling_Simulator/
│
├── algorithms/
│   ├── fcfs.py
│   ├── sjf.py
│   ├── srtf.py
│   ├── round_robin.py
│   ├── priority.py
│   ├── mlfq.py
│   └── context_switch.py
│
├── visualization/
│   └── gantt_chart.py
│
├── data/
│   ├── sample_processes.csv
│   ├── simultaneous_arrivals.csv
│   └── idle_cpu.csv
│
├── tests/
│   ├── test_module1.py
│   ├── test_module2.py
│   ├── test_module3.py
│   └── test_context_switch.py
│
├── main.py
├── requirements.txt
└── README.md
```

## 7. Installation and Setup

### Requirements

- Python 3.10 or later.
- Git.
- Visual Studio Code or another Python-compatible editor.

### Step 1: Clone the Repository

```bash
git clone https://github.com/lesacq/CPU-Scheduling-Simulator.git
```

### Step 2: Enter the Project Directory

```bash
cd CPU-Scheduling-Simulator
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 8. Running the Application

Start the Streamlit application using:

```bash
python -m streamlit run main.py
```

The application will open in your web browser.

If it does not open automatically, use the local URL displayed in the terminal.

## 9. How to Use the Simulator

### Process Input

Users can:

- Enter processes manually.
- Upload CSV files.
- Upload JSON files.
- View the current process list.

Each process contains:

| Field | Description |
|---|---|
| PID | Unique process identifier. |
| Arrival Time | Time at which the process enters the ready queue. |
| Burst Time | Total CPU execution time required. |
| Priority | Priority assigned to the process. |

### Scheduling Algorithms

1. Navigate to the Scheduling Algorithms page.
2. Select an algorithm.
3. Configure its parameters where applicable.
4. Click the Run Selected Algorithm button.
5. View the Gantt chart and performance metrics.

### Performance Comparison

1. Navigate to Performance Comparison.
2. Configure the scheduling parameters.
3. Click Run All Algorithms and Compare.
4. View the comparison table and performance charts.
5. Examine the best-performing algorithm for each metric.

## 10. Performance Metrics

The simulator calculates the following metrics:

- **Completion Time:** The time at which a process finishes execution.
- **Turnaround Time:** Total time from process arrival to completion.
- **Waiting Time:** Total time a process spends waiting in the ready queue.
- **Response Time:** Time between process arrival and its first CPU execution.
- **Context Switches:** Number of process-to-process scheduling switches where applicable.

## 11. Sample Test Datasets

Three CSV datasets are provided in the `data/` directory.

| Dataset | Purpose |
|---|---|
| sample_processes.csv | General scheduling scenarios. |
| simultaneous_arrivals.csv | Tests processes arriving at the same time. |
| idle_cpu.csv | Tests idle CPU periods between process arrivals. |

These datasets help evaluate the behavior of the scheduling algorithms under different conditions.

## 12. Running Automated Tests

The project uses Pytest for automated testing.

Run the complete test suite using:

```bash
python -m pytest -v
```

The test suite covers the scheduling algorithms, input validation, context-switch behavior, and important edge cases.

**Verified test result:** 115 passed, with 4 additional subtests passed.

## 13. Group Responsibilities

The project is divided into three modules:

| Group Member | Responsibility |
|---|---|
| Acquaye Isaiah Leslie | Module 1: FCFS, SJF and SRTF |
| Thompson Samuel Nuertey | Module 2: Round Robin and Priority Scheduling |
| Asiedu Nathaniel | Module 3: Multilevel Feedback Queue and context-switch integration |

The group also collaborated on application integration, testing, documentation, and project presentation.

## 14. Version Control and Collaboration

GitHub is used for source-code management and collaboration.

Repository:

https://github.com/lesacq/CPU-Scheduling-Simulator

Each group member contributes through their own GitHub account. Feature branches and pull requests are used to support code review and controlled integration into the main branch.

## 15. Conclusion

The CPU Scheduling Simulator provides an interactive environment for understanding and evaluating CPU scheduling algorithms.

By implementing six scheduling algorithms, visualizing execution through Gantt charts, and comparing performance metrics, the project demonstrates how different scheduling strategies affect process execution and CPU utilization.

The simulator also provides practical experience in Python programming, software testing, teamwork, version control, and operating systems concepts.

## 16. Acknowledgement

This project was developed as part of the Operating Systems course at Valley View University during the Fall 2026 semester.

