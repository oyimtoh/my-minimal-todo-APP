import streamlit as st
from streamlit import checkbox

import functions



todos = functions.get_todos()
def add_todo():
    todo1 = st.session_state["todo"] + "\n"
    todos.append(todo1)
    functions.save_todos(todos)



st.title("My Todo app")
st.subheader("This is my todo app.")

for number, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(number)
        functions.save_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="enter a todo", label_visibility="hidden", placeholder="Add now todo...",
              key="todo", on_change=add_todo)


