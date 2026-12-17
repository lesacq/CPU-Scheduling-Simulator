
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from algorithms.fcfs import fcfs
from algorithms.sjf import sjf
from algorithms.srtf import srtf
from algorithms.round_robin import round_robin
from algorithms.priority import priority_scheduling
from algorithms.mlfq import schedule as mlfq_schedule

from visualization.gantt_chart import draw_gantt_chart


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CPU Scheduling Simulator",
    page_icon="💻",
    layout="wide"
)

st.title("💻 CPU Scheduling Simulator")

st.markdown("""
### Operating Systems Group Semester Project
**Valley View University | Fall 2026**
""")

st.divider()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "processes" not in st.session_state:
    st.session_state.processes = []

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    [
        "Dashboard",
        "Process Input",
        "Scheduling Algorithms",
        "Performance Comparison"
    ],
    key="main_navigation"
)


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

if page == "Dashboard":

    st.header("Project Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Scheduling Algorithms", "6")
    col2.metric("Modules", "3")
    col3.metric("Programming Language", "Python")

    st.subheader("Available Algorithms")

    st.markdown("""
    **Module 1**
    - First Come First Served (FCFS)
    - Shortest Job First (SJF)
    - Shortest Remaining Time First (SRTF)

    **Module 2**
    - Round Robin (RR)
    - Priority Scheduling with Aging

    **Module 3**
    - Multilevel Feedback Queue (MLFQ)
    """)


# --------------------------------------------------
# PROCESS INPUT PAGE
# --------------------------------------------------

elif page == "Process Input":

    st.header("Process Input")

    st.subheader("Upload a Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV or JSON file",
        type=["csv", "json"],
        key="process_file"
    )

    if uploaded_file is not None:

        try:

            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_json(uploaded_file)

            st.write("Uploaded Dataset")
            st.dataframe(df, use_container_width=True)

            if st.button(
                "Load Uploaded Processes",
                key="load_processes"
            ):

                st.session_state.processes = df.to_dict(
                    orient="records"
                )

                st.success("Processes loaded successfully!")

        except Exception as error:
            st.error(f"Could not read file: {error}")

    st.divider()

    st.subheader("Or Enter Processes Manually")

    with st.form("process_form"):

        pid = st.text_input("Process ID")

        arrival_time = st.number_input(
            "Arrival Time",
            min_value=0,
            step=1
        )

        burst_time = st.number_input(
            "Burst Time",
            min_value=1,
            step=1
        )

        priority = st.number_input(
            "Priority",
            min_value=0,
            step=1
        )

        submitted = st.form_submit_button("Add Process")

        if submitted:

            if not pid.strip():

                st.error("Please enter a Process ID.")

            elif any(
                process["pid"] == pid.strip()
                for process in st.session_state.processes
            ):

                st.error("This Process ID already exists.")

            else:

                st.session_state.processes.append({
                    "pid": pid.strip(),
                    "arrival_time": int(arrival_time),
                    "burst_time": int(burst_time),
                    "priority": int(priority)
                })

                st.success(f"Process {pid} added successfully!")

    st.divider()

    st.subheader("Current Process List")

    if st.session_state.processes:

        process_df = pd.DataFrame(st.session_state.processes)

        st.dataframe(process_df, use_container_width=True)

        if st.button("Clear All Processes", key="clear_processes"):

            st.session_state.processes = []
            st.session_state.latest_result = None
            st.rerun()

    else:

        st.info("No processes added yet.")


# --------------------------------------------------
# SCHEDULING ALGORITHMS PAGE
# --------------------------------------------------

elif page == "Scheduling Algorithms":

    st.header("Run Scheduling Algorithms")

    if not st.session_state.processes:

        st.warning(
            "Please add processes or upload a dataset "
            "on the Process Input page first."
        )

    else:

        st.subheader("Current Processes")

        st.dataframe(
            pd.DataFrame(st.session_state.processes),
            use_container_width=True
        )

        st.divider()

        algorithm = st.selectbox(
            "Select Scheduling Algorithm",
            [
                "FCFS",
                "SJF",
                "SRTF",
                "Round Robin",
                "Priority Scheduling",
                "MLFQ"
            ],
            key="algorithm_selection"
        )

        # Default parameter values
        time_quantum = 2
        rr_context_cost = 0

        aging_interval = 5
        priority_context_cost = 0

        quantums = [2, 4, 8]
        mlfq_context_cost = 1
        aging_threshold = 10

        # Round Robin settings
        if algorithm == "Round Robin":

            st.subheader("Round Robin Parameters")

            time_quantum = st.number_input(
                "Time Quantum",
                min_value=1,
                value=2,
                step=1
            )

            rr_context_cost = st.number_input(
                "Context-Switch Cost",
                min_value=0,
                value=0,
                step=1
            )

        # Priority settings
        elif algorithm == "Priority Scheduling":

            st.subheader("Priority Scheduling Parameters")

            aging_interval = st.number_input(
                "Aging Interval",
                min_value=1,
                value=5,
                step=1
            )

            priority_context_cost = st.number_input(
                "Context-Switch Cost",
                min_value=0,
                value=0,
                step=1
            )

        # MLFQ settings
        elif algorithm == "MLFQ":

            st.subheader("MLFQ Parameters")

            st.write("Configure the time quantum for each queue.")

            q1 = st.number_input(
                "Queue 1 Quantum",
                min_value=1,
                value=2,
                step=1
            )

            q2 = st.number_input(
                "Queue 2 Quantum",
                min_value=1,
                value=4,
                step=1
            )

            q3 = st.number_input(
                "Queue 3 Quantum",
                min_value=1,
                value=8,
                step=1
            )

            quantums = [int(q1), int(q2), int(q3)]

            mlfq_context_cost = st.number_input(
                "Context-Switch Cost",
                min_value=0,
                value=1,
                step=1
            )

            aging_threshold = st.number_input(
                "Aging Threshold",
                min_value=1,
                value=10,
                step=1
            )

        st.divider()

        if st.button(
            "Run Selected Algorithm",
            type="primary",
            key="run_algorithm"
        ):

            try:

                processes = st.session_state.processes

                if algorithm == "FCFS":
                    result = fcfs(processes)

                elif algorithm == "SJF":
                    result = sjf(processes)

                elif algorithm == "SRTF":
                    result = srtf(processes)

                elif algorithm == "Round Robin":

                    result = round_robin(
                        processes,
                        int(time_quantum),
                        int(rr_context_cost)
                    )

                elif algorithm == "Priority Scheduling":

                    result = priority_scheduling(
                        processes,
                        int(aging_interval),
                        int(priority_context_cost)
                    )

                elif algorithm == "MLFQ":

                    result = mlfq_schedule(
                        processes,
                        quantums=quantums,
                        context_switch_cost=int(mlfq_context_cost),
                        aging_threshold=int(aging_threshold)
                    )

                st.session_state.latest_result = {
                    "algorithm": algorithm,
                    "result": result
                }

                st.success(f"{algorithm} completed successfully!")

            except Exception as error:

                st.error(f"Scheduling error: {error}")

        # Display the latest scheduling result
        saved_result = st.session_state.latest_result

        if saved_result is not None:

            result = saved_result["result"]

            st.divider()

            st.header(
                f"Results: {saved_result['algorithm']}"
            )

            # Normalize the different algorithm output formats
            if saved_result["algorithm"] == "MLFQ":

                gantt_data = result["timeline"]
                process_metrics = result["process_metrics"]
                averages = result["averages"]
                context_switches = result["context_switches"]

            else:

                gantt_data = result["gantt_chart"]
                process_metrics = result["processes"]

                averages = {
                    "waiting_time": result["average_waiting_time"],
                    "turnaround_time": result["average_turnaround_time"],
                    "response_time": result["average_response_time"]
                }

                context_switches = sum(
                    1 for segment in gantt_data
                    if segment.get("event") == "context_switch"
                )

            # Performance metrics
            st.subheader("Performance Metrics")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Average Waiting Time",
                f"{averages['waiting_time']:.2f}"
            )

            col2.metric(
                "Average Turnaround Time",
                f"{averages['turnaround_time']:.2f}"
            )

            col3.metric(
                "Average Response Time",
                f"{averages['response_time']:.2f}"
            )

            st.metric(
                "Context Switches",
                context_switches
            )

            # Gantt chart
            st.subheader("Gantt Chart")

            figure = draw_gantt_chart(
                gantt_data,
                saved_result["algorithm"]
            )

            if figure is not None:

                st.pyplot(figure)
                plt.close(figure)

            # Process results
            st.subheader("Process Performance Details")

            st.dataframe(
                pd.DataFrame(process_metrics),
                use_container_width=True
            )


# --------------------------------------------------
# PERFORMANCE COMPARISON PAGE
# --------------------------------------------------

elif page == "Performance Comparison":

    st.header("Performance Comparison")

    if not st.session_state.processes:
        st.warning("Please add or upload processes on the Process Input page.")

    else:
        st.write(
            "Compare all six scheduling algorithms using the same process list."
        )

        st.subheader("Algorithm Parameters")

        col1, col2 = st.columns(2)

        with col1:
            comparison_quantum = st.number_input(
                "Round Robin Time Quantum",
                min_value=1,
                value=2,
                step=1,
                key="comparison_quantum"
            )

            comparison_aging = st.number_input(
                "Priority Aging Interval",
                min_value=1,
                value=5,
                step=1,
                key="comparison_aging"
            )

        with col2:
            comparison_mlfq_context = st.number_input(
                "MLFQ Context Switch Cost",
                min_value=0,
                value=1,
                step=1,
                key="comparison_mlfq_context"
            )

            comparison_mlfq_aging = st.number_input(
                "MLFQ Aging Threshold",
                min_value=1,
                value=10,
                step=1,
                key="comparison_mlfq_aging"
            )

        comparison_quantums = [2, 4, 8]

        st.caption(
            "MLFQ queue quantums are fixed at 2, 4 and 8."
        )

        if st.button("Run All Algorithms and Compare", type="primary"):

            processes = [
                process.copy()
                for process in st.session_state.processes
            ]

            comparison_results = []

            algorithms = [
                (
                    "FCFS",
                    lambda: fcfs(processes)
                ),
                (
                    "SJF",
                    lambda: sjf(processes)
                ),
                (
                    "SRTF",
                    lambda: srtf(processes)
                ),
                (
                    "Round Robin",
                    lambda: round_robin(
                        processes,
                        comparison_quantum
                    )
                ),
                (
                    "Priority Scheduling",
                    lambda: priority_scheduling(
                        processes,
                        comparison_aging
                    )
                ),
                (
                    "MLFQ",
                    lambda: mlfq_schedule(
                        processes,
                        quantums=comparison_quantums,
                        context_switch_cost=comparison_mlfq_context,
                        aging_threshold=comparison_mlfq_aging
                    )
                )
            ]

            try:
                for algorithm_name, run_algorithm in algorithms:

                    result = run_algorithm()

                    if algorithm_name == "MLFQ":
                        averages = result["averages"]
                        context_switches = result.get(
                            "context_switches", 0
                        )

                    else:
                        averages = {
                            "waiting_time": result[
                                "average_waiting_time"
                            ],
                            "turnaround_time": result[
                                "average_turnaround_time"
                            ],
                            "response_time": result[
                                "average_response_time"
                            ]
                        }

                        context_switches = sum(
                            1 for segment in result["gantt_chart"]
                            if segment.get("event") == "context_switch"
                        )

                    comparison_results.append({
                        "Algorithm": algorithm_name,
                        "Average Waiting Time": round(
                            averages["waiting_time"], 2
                        ),
                        "Average Turnaround Time": round(
                            averages["turnaround_time"], 2
                        ),
                        "Average Response Time": round(
                            averages["response_time"], 2
                        ),
                        "Context Switches": context_switches
                    })

                st.session_state.comparison_results = (
                    comparison_results
                )

                st.success("All six algorithms completed successfully!")

            except Exception as error:
                st.error(f"Comparison failed: {error}")

        if st.session_state.get("comparison_results"):

            results_df = pd.DataFrame(
                st.session_state.comparison_results
            )

            st.subheader("Performance Comparison Table")

            st.dataframe(
                results_df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Average Waiting Time")

            waiting_chart = results_df.set_index(
                "Algorithm"
            )[["Average Waiting Time"]]

            st.bar_chart(waiting_chart)

            st.subheader("Average Turnaround Time")

            turnaround_chart = results_df.set_index(
                "Algorithm"
            )[["Average Turnaround Time"]]

            st.bar_chart(turnaround_chart)

            st.subheader("Average Response Time")

            response_chart = results_df.set_index(
                "Algorithm"
            )[["Average Response Time"]]

            st.bar_chart(response_chart)

            st.subheader("Context Switch Comparison")

            context_chart = results_df.set_index(
                "Algorithm"
            )[["Context Switches"]]

            st.bar_chart(context_chart)

            st.subheader("Best Performing Algorithms")

            best_waiting = results_df.loc[
                results_df["Average Waiting Time"].idxmin()
            ]

            best_turnaround = results_df.loc[
                results_df["Average Turnaround Time"].idxmin()
            ]

            best_response = results_df.loc[
                results_df["Average Response Time"].idxmin()
            ]

            st.write(
                f"**Lowest Average Waiting Time:** "
                f"{best_waiting['Algorithm']} "
                f"({best_waiting['Average Waiting Time']})"
            )

            st.write(
                f"**Lowest Average Turnaround Time:** "
                f"{best_turnaround['Algorithm']} "
                f"({best_turnaround['Average Turnaround Time']})"
            )

            st.write(
                f"**Lowest Average Response Time:** "
                f"{best_response['Algorithm']} "
                f"({best_response['Average Response Time']})"
            )
