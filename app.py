import streamlit as st
from detector import analyze_email

# 1. Page Configuration & Styling
st.set_page_config(
    page_title="AI Phishing Threat Detector", 
    page_icon="🛡️", 
    layout="wide"
)

st.markdown("""
    <style>
    .main-title {
        font-size: 36px;
        font-weight: 700;
        color: #FF4B4B;
        margin-bottom: 0px;
    }
    .sub-title {
        font-size: 16px;
        color: #6c757d;
        margin-bottom: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Header Section
st.markdown('<p class="main-title">🛡️ Email Phishing & Threat Detector Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Powered by LangChain, Google Gemini, and Pydantic Structured Outputs</p>', unsafe_allow_html=True)

# Initialize session state for demo sample text
if "email_text" not in st.session_state:
    st.session_state.email_text = ""

# 3. Sidebar Configuration
with st.sidebar:
    st.header("Control Panel")
    api_key = st.text_input("Enter Gemini API Key", type="password")
    
    st.divider()
    st.markdown("### 📌 Quick Guide")
    st.markdown("1. Enter your Gemini API key.")
    st.markdown("2. Click **Load Demo Sample** or paste text.")
    st.markdown("3. Click analyze to trigger the AI agent.")
    
    if st.button("Load Demo Sample"):
        st.session_state.email_text = """From: admin-support@secure-apple-id.com
Subject: Final Notice: Your Apple ID is locked!
Dear User, We detected unauthorized login attempts. If you do not verify your credentials within 24 hours, your account will be permanently terminated. Click here: http://bit.ly/apple-verify-secure"""
        st.rerun()

# 4. Main Interface Layout
email_input = st.text_area(
    "Paste Raw Email Content (Headers & Body):", 
    value=st.session_state.email_text,
    height=250
)

# 5. Analysis Trigger
if st.button("Analyze Threat Level", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Please enter your Google Gemini API Key in the sidebar.")
    elif not email_input.strip():
        st.warning("⚠️ Please paste or load an email to analyze.")
    else:
        with st.spinner(" AI Agent is scanning headers and content..."):
            try:
                result = analyze_email(email_input, api_key)
                
                st.divider()
                st.subheader("📊 Threat Assessment Results")
                
                m_col1, m_col2, m_col3 = st.columns(3)
                with m_col1:
                    st.metric(label="Calculated Risk Score", value=f"{result.risk_score} / 100")
                with m_col2:
                    st.metric(label="Assigned Risk Tier", value=result.risk_level)
                with m_col3:
                    st.metric(label="Detection Engine", value="Gemini + LangChain")
                
                st.progress(result.risk_score / 100)
                
                if result.risk_level == "CRITICAL":
                    st.error("🚨 **CRITICAL THREAT DETECTED:** High probability of a targeted phishing attack.")
                elif result.risk_level == "HIGH":
                    st.warning("⚠️ **HIGH RISK:** Suspicious indicators found. Do not click links.")
                elif result.risk_level == "MEDIUM":
                    st.info("🧐 **MEDIUM RISK:** Exercise caution and verify sender identity.")
                else:
                    st.success("✅ **LOW RISK:** Appears safe, but maintain normal vigilance.")
                
                tab1, tab2, tab3 = st.tabs(["🔍 Header Analysis", "📝 Content Breakdown", "💡 Recommendation"])
                with tab1:
                    st.write(result.header_analysis)
                with tab2:
                    st.write(result.body_analysis)
                with tab3:
                    st.success(result.recommendation)
                    
            except Exception as e:
                st.error(f"Error during analysis: {e}")
