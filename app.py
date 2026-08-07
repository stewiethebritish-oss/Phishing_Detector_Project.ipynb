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
    /* Default app text color */
    .stApp {
        color: #00FF66;
    }
    /* Main body headings and text */
    h1, h2, h3, h4, h5, h6, p, label {
        color: #00FF66 !important;
    }
    /* Target ONLY sidebar text and make it clean white */
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3, 
    section[data-testid="stSidebar"] p, 
    section[data-testid="stSidebar"] label, 
    section[data-testid="stSidebar"] span {
        color: #FFFFFF !important;
    }
    .centered-title {
        text-align: center;
        font-size: 48px; /* Increased size here */
        font-weight: 800;
        color: #00FF66 !important;
        margin-bottom: 5px;
    }
    .centered-subtitle {
        text-align: center;
        font-size: 18px; /* Slightly larger subtitle */
        color: #00FF66 !important;
        margin-bottom: 30px;
    }
    /* Style the primary button to be jet black with neon green text */
    .stButton > button[kind="primary"] {
        background-color: #000000 !important;
        color: #00FF66 !important;
        border: 1px solid #00FF66 !important;
    }
    .stButton > button[kind="primary"]:hover {
        background-color: #111111 !important;
        border-color: #00FF66 !important;
    }
    .footer {
        text-align: center;
        font-size: 14px;
        color: #00FF66 !important;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)
# 2. Centered Header Section
st.markdown('<p class="centered-title">🛡️ Email Phishing & Threat Detector Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="centered-subtitle">AI-Powered Cybersecurity Threat Classifier</p>', unsafe_allow_html=True)

# 3. Sidebar Configuration
with st.sidebar:
    st.image("https://img.icons8.com/color/96/cyber-security.png", width=70)
    st.header("Control Panel")
    api_key = st.text_input("Enter Gemini API Key", type="password")
    
    st.divider()
    st.markdown("### 📌 Threat Tiers Guide")
    st.markdown("🚨 **CRITICAL** (70-100)")
    st.markdown("⚠️ **HIGH** (50-69)")
    st.markdown("⚡ **MEDIUM** (30-49)")
    st.markdown("✅ **LOW** (0-29)")

# 4. Main Interface Layout
col1, col2 = st.columns([2, 1])

with col1:
    email_input = st.text_area(
        "Paste Raw Email Content (Headers & Body):", 
        height=250,
        placeholder="Paste suspicious email text here..."
    )

with col2:
    st.markdown("### 🔍 Quick Instructions")
    st.markdown("1. Enter your Gemini API key in the sidebar.")
    st.markdown("2. Paste raw email headers and body.")
    st.markdown("3. Click **Analyze Threat Level** below.")

# 5. Analysis Trigger
if st.button("Analyze Threat Level", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Please enter your Google Gemini API Key in the sidebar.")
    elif not email_input.strip():
        st.warning("⚠️ Please paste an email to analyze.")
    else:
        with st.spinner("🤖 AI Agent is scanning headers and content..."):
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
                    st.info("⚡ **MEDIUM RISK:** Exercise caution and verify sender identity.")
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

# 6. Footer Section
st.markdown('<p class="footer">Powered by LangChain, Google Gemini, and Pydantic Structured Outputs</p>', unsafe_allow_html=True)
