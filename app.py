import streamlit as st
st.set_page_config(page_title="TO DO LIST", layout="centered")
st.title("PERSONAL TO DO LIST")

#initialise session state
if "task" not in st.session_state:
    st.session_state.task=[]


#create a list to hold task to delete
task_to_delete=[]
#add new task
with st.form(key="new_task_form"):
    new_task=st.text_input("enter new task",value="")
    submitted=st.form_submit_button("add task")
    if submitted and new_task.strip() !="":
        st.session_state.task.append({"task":new_task,"done":False})

st.subheader("your tasks")
if st.session_state.task:
    for i,t in enumerate(st.session_state.task):
        col1,col2,col3=st.columns([0.1,0.8,0.1])
        with col1:
            done=st.checkbox("",value=t["done"],key=f"done_{i}")
            st.session_state.task[i]["done"]=done
        with col2:
            st.markdown(f"<strike>{t["task"]}" if t["done"] else t["task"], unsafe_allow_html=True)
        with col3:
            if st.button("🗑️",key=f"delete_{i}"):
                task_to_delete.append(i)
                for i in task_to_delete:
                    st.session_state.task.pop(i)
                st.rerun()
else:
    st.info("not task yet please add")