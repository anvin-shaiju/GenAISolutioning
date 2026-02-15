import streamlit as st
from functools import lru_cache

# --- Page Configuration (MUST be first Streamlit call) ---
st.set_page_config(
    page_title="Performance Analysis",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Hide any <hr> separators and clear default Streamlit lines ---
st.markdown(
    """
    <style>
      /* globally hide hr elements */
      hr { display: none !important; }

      /* optional: if Streamlit injects lines via borders, hide those too */
      .css-1v3fvcr,  /* a common tab-container class */
      .css-12ttj6m { /* main block container border, class may vary */
        border: none !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Load External CSS (cached) ---
@st.cache_data
def load_css(path: str) -> str:
    with open(path) as f:
        return f"<style>{f.read()}</style>"

st.markdown(load_css("styles/style.css"), unsafe_allow_html=True)

# --- Header (no border-bottom now) ---
st.markdown(
    """
    <div style="
        display: flex; 
        justify-content: center; 
        align-items: center;
        background-color: #f8f9fa;
        padding: 10px 20px;
      ">
        <div style="
            font-size: 32px; 
            font-weight: 600; 
            color: #333;
            text-align: center; 
            font-family: 'Poppins', sans-serif;
        ">
            PerfInsights – Performance Analysis Platform
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Invisible spacer between header and tabs ---
st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# --- Sidebar Rendering ---
from components.sidebar import render_sidebar
render_sidebar()

# --- Tabs Definition ---
tabs = [
    "Infrastructure Metric Analysis",
    "Application Log Analysis",
    "Application Architecture Analysis",
    "Chat Bot",
    "Chat with Documents",  # <-- Add this tab
    "Prompts",
]
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(tabs)

# --- Tab 1: Infrastructure Metrics ---
from components.infra_analysis import render_infra_analysis
with tab1:
    try:
        render_infra_analysis()
    except Exception as e:
        st.error(f"Infrastructure Metric Analysis failed: {e}")

# --- Tab 2: Application Logs ---
from components.applog_analysis import render_applog_analysis
with tab2:
    try:
        render_applog_analysis()
    except Exception as e:
        st.error(f"Application Log Analysis failed: {e}")

# --- Tab 3: Architecture Analysis ---
from components.analyze_architecture import render_analyze_architecture
with tab3:
    try:
        render_analyze_architecture()
    except Exception as e:
        st.error(f"Architecture Analysis failed: {e}")

# --- Tab 4: Chatbot ---
from components.chatbot import render_chatbot
with tab4:
    try:
        render_chatbot()
    except Exception as e:
        st.error(f"Chatbot failed: {e}")

# --- Tab 5: Chat with Documents ---
from components.get_details import render_get_details
with tab5:
    try:
        render_get_details()
    except Exception as e:
        st.error(f"Chat with Documents failed: {e}")

# --- Tab 6: Prompt Configuration ---
from components.prompts import render_configure_analysis_format
with tab6:
    try:
        render_configure_analysis_format()
    except Exception as e:
        st.error(f"Prompt Configuration failed: {e}")
