import streamlit as st, subprocess
st.title('Tiny Local AI')
q=st.text_input('Ask a question')
if q:
    st.text(subprocess.run(['python','agent.py',q],capture_output=True,text=True).stdout)
