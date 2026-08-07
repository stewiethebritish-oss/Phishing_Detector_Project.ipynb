import streamlit as st
from detector import analyze_threat

# 1. Page Configuration & Styling
st.set_page_config(
    page_title="Multi-Channel Threat Detector", 
    page_icon="🛡️", 
    layout="wide"
)

st.markdown("""
    <style>
    .main-title {
        font-size: 34px;
        font-weight: 700;
        color: #FF4B4B;
        margin-bottom: 0px;
    }
    .sub-title {
        font-size: 15px;
        color: #6c757d;
        margin-bottom: 25px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Header Section
st.markdown('<p class="main-title">🛡️ Multi-Channel Phishing & Threat Detector Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Advanced AI Security Scanner for Emails, SMS Text Messages, and Malicious URLs</p>', unsafe_allow_html=True)

# 3. Sidebar Configuration
with st.sidebar:
    st.image("https://img.icons8.com/color/96/cyber-security.png", width=80)
    st.header("Configuration")
    api_key = st.text_input("Enter Gemini API Key", type="password", help="Get your key from Google AI Studio")
    
    st.divider()
    st.markdown("### 📌 Threat Tiers Guide")
    st.markdown("🚨 **CRITICAL** (70-100)")
    st.markdown("⚠️ **HIGH** (50-69)")
    st.markdown("⚡ **MEDIUM** (30-49)")
    st.markdown("✅ **LOW** (0-29)")
    
    st.divider()
    st.info("BCA AI/ML Training Project — Expanded Edition.")

# 4. Main Interface Layout
col1, col2 = st.columns([2, 1])

with col1:
    # Channel Selector
    threat_category = st.selectbox(
        "Select Input Channel Type:",
        ["Email", "SMS Text Message", "Phishing URL / Link"]
    )
    
    # Dynamic placeholder based on selection
    if threat_category == "Email":
        placeholder_text = "From: support@bank-security.com\nSubject: Urgent Account Lock...\n\nClick here to verify your details."
    elif threat_category == "SMS Text Message":
        placeholder_text = "ALERT: Your package delivery failed due to incorrect address. Pay $1.99 redelivery fee here: https://bit.ly/track-pkg-update"
    else:
        placeholder_text = "https://secure-login-apple-id-account-update.com/signin"

    input_data = st.text_area(
        f"Paste Content for {threat_category}:", 
        height=240,
        placeholder=placeholder_text
    )

with col2:
    st.markdown("### 🔍 Quick Guide")
    st.markdown("1. Enter your Gemini API key.")
    st.markdown("2. Choose your input channel type.")
    st.markdown("3. Paste the suspicious text or link.")
    st.markdown("4. Click analyze to trigger the AI agent workflow.")
    
    # Quick sample loader button
    if st.button("Load Demo Sample"):
        if threat_category == "Email":
            st.session_state.demo_text = "From: alert@netflix-billing.com\nSubject: Payment Failed\n\nYour membership is suspended. Update info: http://net-flix-update.support"
        elif threat_category == "SMS Text Message":
            st.session_state.demo_text = "URGENT: Your SBI Bank account will be blocked today. Update PAN card immediately via link: https://sbi-update-kyc.xyz"
        else:
            st.session_state.demo_text = "http://paypal-security-login-token-verify.ru/auth"
        st.rerun()

# Handle demo text injection state
if "demo_text" in st.session_state and not input_data:
    input_data = st.session_state.demo_text

# 5. Analysis Trigger & Execution
if st.button("Analyze Threat Level", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Please enter your Google Gemini API Key in the sidebar.")
    elif not input_data.strip():
        st.warning(f"⚠️ Please enter data into the {threat_category} text box.")
    else:
        with st.spinner(f"🤖 AI Agent is evaluating {threat_category} vectors and heuristics..."):
            try:
                # Call multi-channel backend analyzer
                result = analyze_threat(input_data, threat_category, api_key)
                
                st.divider()
                st.subheader("📊 Threat Assessment Results")
                
                # Metrics Row
                m_col1, m_col2, m_col3 = st.columns(3)
                with m_col1:
                    st.metric(label="Risk Score", value=f"{result.risk_score} / 100")
                with m_col2:
                    st.metric(label="Risk Tier", value=result.risk_level)
                with m_col3:
                    st.metric(label="Channel Scanned", value=result.threat_type)
                
                # Visual Risk Meter
                st.progress(result.risk_score / 100)
                
                # Banner notification
                if result.risk_level == "CRITICAL":
                    st.error(f"🚨 **CRITICAL THREAT:** High probability of malicious intent. Do not click links or respond.")
                elif result.risk_level == "HIGH":
                    st.warning(f"⚠️ **HIGH RISK:** Suspicious indicators identified. Exercise extreme caution.")
                elif result.risk_level == "MEDIUM":
                    st.info(f"⚡ **MEDIUM RISK:** Ambiguous or unusual patterns found.")
                else:
                    st.success(f"✅ **LOW RISK:** Input appears benign, but remain vigilant.")
                
                # Detailed Tabs
                tab1, tab2, tab3 = st.tabs(["🔍 Indicator & Pattern Breakdown", "🔗 Payload / Link Evaluation", "💡 Recommended Action"])
                
                with tab1:
                    st.write(result.indicator_analysis)
                with tab2:
                    st.write(result.payload_risk)
                with tab3:
                    st.success(result.recommendation)
                    
            except Exception as e:
                st.error(f"An error occurred during analysis: {e}")
