# pages/05_Schedule_&_Task_Management.py

import streamlit as st
import datetime
from ai.client import get_ai_model
from ai.prompts import create_scheduler_prompt

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Schedule & Tasks", page_icon="📅", layout="wide")


with st.container(gap=None, border=False):
    col_title, _ = st.columns([3, 1], gap=None)
    with col_title:
        st.title("Schedule & Task Management")
        st.markdown("Add your fixed schedule items (like classes) and your to-do list. Then, let the AI optimizer help you build the perfect week!")


with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")


# --- INITIALIZE SESSION STATE ---
if 'schedule_items' not in st.session_state:
    st.session_state.schedule_items = []
if 'tasks' not in st.session_state:
    st.session_state.tasks = []

# --- UI FOR SCHEDULE & TASKS ---
col1, col2 = st.columns(2, gap="medium")

# --- COLUMN 1: WEEKLY SCHEDULE ---
with col1:
    with st.container(gap=None, border=True):
        with st.container(gap="medium", border=False):
            st.header("1. Weekly Schedule")

            with st.form("schedule_form", clear_on_submit=True, border=False):
                st.markdown("##### Add a New Schedule Item")
                event_name = st.text_input("Event Name (e.g., 'COMM 230 Class')")
                event_day = st.selectbox(
                    "Day of the Week",
                    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
                )
                start_time = st.time_input("Start Time", datetime.time(9, 0))
                end_time = st.time_input("End Time", datetime.time(10, 0))
                
                submitted = st.form_submit_button("Add to Schedule")
                if submitted and event_name:
                    st.session_state.schedule_items.append({
                        "event": event_name,
                        "day": event_day,
                        "start": start_time,
                        "end": end_time
                    })
                    st.rerun()

        st.markdown("---")

        with st.container(gap="medium", border=False):
            st.markdown("##### Current Schedule")

            if not st.session_state.schedule_items:
                st.info("Your schedule is empty. Add some items above.")
            else:
                # Sort items by day and start time for clarity
                sorted_schedule = sorted(st.session_state.schedule_items, key=lambda x: (["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"].index(x['day']), x['start']))
                for i, item in enumerate(sorted_schedule):
                    with st.container(border=True):
                        st.markdown(f"**{item['event']}**")
                        st.write(f"{item['day']}, {item['start'].strftime('%I:%M %p')} - {item['end'].strftime('%I:%M %p')}")
                        if st.button("Remove", key=f"del_sched_{i}", use_container_width=True):
                            # Find the original index before sorting to remove the correct item
                            original_index = st.session_state.schedule_items.index(item)
                            st.session_state.schedule_items.pop(original_index)
                            st.rerun()

# --- COLUMN 2: TASK LIST ---
with col2:
    with st.container(gap=None, border=True):
        with st.container(gap="medium", border=False):
            st.header("2. Task List")

            with st.form("task_form", clear_on_submit=True, border=False):
                st.markdown("##### Add a New Task")
                task_desc = st.text_input("Task Description (e.g., 'Read Chapter 5 for Econ')")
                task_priority = st.selectbox("Priority", ["High", "Medium", "Low"])
                task_duration = st.number_input("Estimated Time (in hours)", min_value=0.5, max_value=10.0, step=0.5, value=1.0)

                submitted = st.form_submit_button("Add to Task List")
                if submitted and task_desc:
                    st.session_state.tasks.append({
                        "task": task_desc,
                        "priority": task_priority,
                        "duration_hr": task_duration
                    })
                    st.rerun()
            
        st.markdown("---")

        with st.container(gap="medium", border=False):
            st.markdown("##### Current Tasks")

            if not st.session_state.tasks:
                st.info("Your task list is empty. Add some tasks above.")
            else:
                for i, task in enumerate(st.session_state.tasks):
                    with st.container(border=True):
                        st.markdown(f"**{task['task']}**")
                        st.write(f"Priority: {task['priority']} | Estimated Time: {task['duration_hr']} hours")
                        if st.button("Remove", key=f"del_task_{i}", use_container_width=True):
                            st.session_state.tasks.pop(i)
                            st.rerun()


with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")


# --- AI OPTIMIZATION SECTION ---
with st.container(gap="medium", border=True):
    st.header("3. AI Schedule Optimizer")

    if st.button("Optimize My Week!", type="primary"):
        if not st.session_state.schedule_items and not st.session_state.tasks:
            st.warning("Please add at least one schedule item or task to get an analysis.")
        else:
            with st.spinner("Atlas is analyzing your week and finding efficiencies..."):
                # 1. Format the data into a clean string for the AI
                schedule_str = "\n".join([f"- {item['event']} on {item['day']} from {item['start'].strftime('%I:%M %p')} to {item['end'].strftime('%I:%M %p')}" for item in st.session_state.schedule_items])
                tasks_str = "\n".join([f"- {task['task']} (Priority: {task['priority']}, Estimated: {task['duration_hr']} hours)" for task in st.session_state.tasks])
                
                user_data_prompt = f"""
                Here is my information:

                **FIXED SCHEDULE:**
                {schedule_str if schedule_str else "No fixed schedule items provided."}

                **FLEXIBLE TASK LIST:**
                {tasks_str if tasks_str else "No tasks provided."}
                """

                # 2. Get AI model and prompt
                model = get_ai_model()
                system_prompt = create_scheduler_prompt()
                
                # 3. Send to AI and get response
                # For this one-off task, we don't need to maintain chat history
                response = model.generate_content([system_prompt, user_data_prompt])
                
                # 4. Display the AI-generated plan
                st.markdown("---")
                st.subheader("Your Optimized Weekly Plan from Atlas")
                st.markdown(response.text)