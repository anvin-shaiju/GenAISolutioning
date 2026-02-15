import streamlit as st
from components.analyze_architecture import render_analyze_architecture
from components.chat_document import render_get_details
from components.automated_performance import render_automated_performance
from components.infra_analysis import render_infra_analysis
from components.applog_analysis import render_applog_analysis
from components.performance_analysis import render_run_loadrunner_analysis
from components.sidebar import render_sidebar
from components.prompts import render_configure_analysis_format
from components.jmeter_analysis import jmeter_test_analysis
from components.chatbot import render_chatbot
#from components.model_handler import get_model_response 


# Ensure this is the first Streamlit command
st.set_page_config(page_title="Performance Analysis", page_icon="📝", layout="wide", initial_sidebar_state="collapsed")

# Increase font size for all text elements
st.markdown(
    """
    <style>
        body, .stApp, .block-container {
            font-size: 20px !important;
        }
        .stHeader, .stSubheader, .stText, .stMarkdown {
            font-size: 22px !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.header("PerfInsights - Performance Analysis Platform")

# Render the sidebar with additional collapsible panels
render_sidebar()

# Tabs for different functionalities
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "1️⃣ Architecture Analysis", 
    "2️⃣ LoadRunner Analysis",
    "3️⃣ Infrastructure Metrics Analysis", 
    "4️⃣ Application Log Analysis",
    "5️⃣ Document Analysis", 
    "6️⃣ Agentic AI Analysis", 
    "7️⃣ Prompts",
    "8️⃣ ChatBot"
])

# Analyze Architecture from Image
with tab1:
    try:
        render_analyze_architecture()
    except Exception as e:
        st.error(f"Error in Analyze Architecture: {e}")


# LoadRunner Analysis
with tab2:
    try:
        render_run_loadrunner_analysis()
    except Exception as e:
        st.error(f"Error in Application Performance Analysis: {e}")
        
# Infrastructure Analysis
with tab3:
    try:
        render_infra_analysis()
    except Exception as e:
        st.error(f"Error in Infrastructure Analysis: {e}")

        
# Log Analysis
with tab4:
    try:
        render_applog_analysis()
    except Exception as e:
        st.error(f"Error in Application Log Analysis: {e}")
        
# Get Details from Documents
with tab5:
    try:
        render_get_details()
    except Exception as e:
        st.error(f"Error in Get Details: {e}")

# Automated Performance Analysis
with tab6:
    try:
        render_automated_performance()
    except Exception as e:
        st.error(f"Error in Automated Performance: {e}")


    
# Customize Prompts
with tab7:
    st.subheader("Prompts")
    render_configure_analysis_format()
    
# Chat
with tab8:
    try:
        render_chatbot()
    except Exception as e:
        st.error(f"Error in ChatBot: {e}")
