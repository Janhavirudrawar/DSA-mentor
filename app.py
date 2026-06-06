import streamlit as st
from backend import get_response
from prompt import context


st.set_page_config(page_title="DSA Mentor AI", page_icon="🧠")
st.title("🧠 DSA Mentor AI")
st.write("Your AI DSA learning coach using Gemini")

# -memory
if "messages" not in st.session_state:
    st.session_state.messages = context.copy()

if "level" not in st.session_state:
    st.session_state.level = 1

if "problem" not in st.session_state:
    st.session_state.problem = ""


selected_level = st.selectbox(
    "Select Hint Level",
    [1, 2, 3, 4],
    
)
st.session_state.selected_level = selected_level
st.progress(st.session_state.level / 4)
st.info(f"Level {st.session_state.level} / 4")
# input

user_input = st.text_input("Enter your DSA question:")

# button
if st.button("Get Hint"):
    
    if user_input:
        st.session_state.level = st.session_state.selected_level
        st.session_state.problem = user_input
        # add user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # get AI response
        response = get_response(
            st.session_state.messages,
            st.session_state.level
        )

        # add assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

if st.button("Next Hint"):
    if st.session_state.problem:
        if st.session_state.level < 4:
            st.session_state.level += 1
            response = get_response(
            st.session_state.messages,
            st.session_state.level
            )
            st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })
        else :
          
             st.warning("Maximum hint level reached (4). Try solving the problem now.") 
    
    else :
        st.warning("Please enter a problem first.")

if st.button("Reset Chat"):
    st.session_state.messages = context.copy()
    st.session_state.level = 1
    st.session_state.problem = ""
    st.rerun()

# display
# for msg in st.session_state.messages[1:]:  # skip system prompt
#     if msg["role"] == "user":
#         st.markdown(f"**🧑 You:** {msg['content']}")
#     else:
#         st.markdown(f"**🤖 AI:** {msg['content']}")

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])