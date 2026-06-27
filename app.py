import streamlit as st

st.set_page_config(
    page_title="DriveIQ – Automotive Careers",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load custom CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Session state initialization
if "page" not in st.session_state:
    st.session_state.page = "home"
if "interview_started" not in st.session_state:
    st.session_state.interview_started = False
if "messages" not in st.session_state:
    st.session_state.messages = []
if "applicant_data" not in st.session_state:
    st.session_state.applicant_data = {}
if "interview_score" not in st.session_state:
    st.session_state.interview_score = None
if "resume_analyzed" not in st.session_state:
    st.session_state.resume_analyzed = False

# Navigation
from components.navbar import render_navbar
render_navbar()

# Router
page = st.session_state.page

if page == "home":
    from pages.home import render_home
    render_home()
elif page == "about":
    from pages.about import render_about
    render_about()
elif page == "careers":
    from pages.careers import render_careers
    render_careers()
elif page == "apply":
    from pages.apply import render_apply
    render_apply()
elif page == "interview":
    from pages.interview import render_interview
    render_interview()
elif page == "report":
    from pages.report import render_report
    render_report()
