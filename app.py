%%writefile app.py
import streamlit as st
from detector import analyze_email

st.set_page_config(page_title="Phishing Threat Detector", page_icon="🛡️", layout="wide")

st.title("🚨 Email Phishing & Threat Detector Agent")
st.markdown("An AI-powered cybersecurity classifier built with **LangChain** and **Google Gemini**.")

# Sidebar for API Key
st.sidebar.header("Configuration")
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

# Main interface
email_input = st.text_area("Paste Raw Email (Headers & Body):", height=220)

if st.button("Analyze Threat Level", type="primary"):
    if not api_key:
        st.error("Please enter your Google Gemini API Key in the sidebar.")
    elif not email_input.strip():
        st.warning("Please paste an email to analyze.")
    else:
        with st.spinner("AI Agent is scanning headers and content..."):
            try:
                result = analyze_email(email_input, api_key)
                
                # Display Risk Banner
                st.divider()
                if result.risk_level == "CRITICAL":
                    st.error(f"### Risk Level: {result.risk_level} ({result.risk_score}/100)")
                elif result.risk_level == "HIGH":
                    st.warning(f"### Risk Level: {result.risk_level} ({result.risk_score}/100)")
                elif result.risk_level == "MEDIUM":
                    st.info(f"### Risk Level: {result.risk_level} ({result.risk_score}/100)")
                else:
                    st.success(f"### Risk Level: {result.risk_level} ({result.risk_score}/100)")
                
                # Display Detailed Analysis
                col1, col2 = st.columns(2)
                with col1:
                    st.subheader("🔍 Header & Domain Analysis")
                    st.write(result.header_analysis)
                with col2:
                    st.subheader("🔍 Content & Body Analysis")
                    st.write(result.body_analysis)
                
                st.subheader("💡 Recommended Actions")
                st.info(result.recommendation)
                
            except Exception as e:
                st.error(f"Error during analysis: {e}")
