import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title = "Youtube Video Analyzer",
    layout = "centered"
)
st.title("▶️AI Youtube Video Analyzer")

@st.cache_resource
#cache - fast access . temp storage => most freq accessed
def get_agent():
    agent =  build_youtube_agent()
    if agent is None:
        raise RuntimeError("build_youtube_agent() returned None. Check youtube_analyzer.py.")
    return agent

agent = get_agent()

#input box

video_url = st.text_input("enter youtube Video Link") # str

button = st.button("Analyze Video") #true / false

if video_url and button:
    with st.spinner("Analyzing video...."):
        response = agent.run(
            f"Analyze this video:{video_url}"
        )
    st.markdown(response.content)


