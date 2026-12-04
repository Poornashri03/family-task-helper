import streamlit as st
from datetime import date, time

st.set_page_config(page_title="Family Task Helper", page_icon="📝")

st.title("📝 Family Task Helper")
st.write("Add a task and see it in your upcoming list.")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

with st.form("task_form"):
    task = st.text_input("What is the task?")
    task_date = st.date_input("Date", value=date.today())
    task_time = st.time_input("Time", value=time(10, 0))
    submitted = st.form_submit_button("Save task")

if submitted:
    if task.strip():
        st.session_state.tasks.append({
            "task": task.strip(),
            "date": task_date.strftime("%d %b %Y"),
            "time": task_time.strftime("%I:%M %p"),
        })
        st.success("Task saved!")
    else:
        st.warning("Please enter a task first.")

st.subheader("Upcoming tasks")

if st.session_state.tasks:
    for item in st.session_state.tasks:
        st.write(f"• **{item['task']}** — {item['date']}, {item['time']}")
else:
    st.info("No tasks yet. Add one above.")