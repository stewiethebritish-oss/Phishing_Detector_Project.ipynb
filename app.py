import streamlit as st
from detector import analyze_email

# 1. Page Configuration & Styling
st.set_page_config(
    page_title="AI Phishing Threat Detector", 
    page_icon="🛡️", 
    layout="wide"
)

# Custom CSS injection for the neon/cyber styling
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
        font-size: 56px !important; /* Massive title size */
        font-weight: 900;
        color: #00FF66 !important;
        margin-bottom: 0px;
        line-height: 1.1;
    }
    .centered-subtitle {
        text-align: center;
        font-size: 22px !important; /* Larger subtitle to match */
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
    .stAlert {
        border-radius: 10px;
    }
    .footer {
        text-align: center;
        font-size: 14px;
        color: #00FF66 !important;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Header Section
st.markdown('<p class="centered-title">🛡️ Email Phishing & Threat Detector Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="centered-subtitle">Powered by LangChain, Google Gemini, and Pydantic Structured Outputs</p>', unsafe_allow_html=True)

# 3. Sidebar Configuration
with st.sidebar:
    st.image("https://img.icons8.com/color/96/cyber-security.png", width=80)
    st.header("Control Panel")
    api_key = st.text_input("Enter Gemini API Key", type="password", help="Get your key from Google AI Studio")
    
    st.divider()
    st.markdown("### 📌 Threat Tiers Guide")
    st.markdown("🚨 **CRITICAL** (70-100)")
    st.markdown("⚠️ **HIGH** (50-69)")
    st.markdown("⚡ **MEDIUM** (30-49)")
    st.markdown("✅ **LOW** (0-29)")
    
    st.divider()
    st.info("Developed for BCA 3rd Year AI/ML Summer Training Project.")

# 4. Main Interface Layout
col1, col2 = st.columns([2, 1])

with col1:
    email_input = st.text_area(
        "Paste Raw Email Content (Include Headers & Body for best results):", 
        height=280,
        placeholder="From: security-update@bank-login.com\nSubject: URGENT: Account Suspended...\n\nClick here immediately to verify your details."
    )

with col2:
    st.markdown("### 🔍 Quick Instructions")
    st.markdown("1. Enter your API key in the sidebar.")
    st.markdown("2. Paste any email sample into the box.")
    st.markdown("3. Click **Analyze Threat Level** to run the AI agent workflow.")
    
    # Quick fill sample button for quick demonstration during presentation
    if st.button("Load Sample Phishing Email"):
        st.session_state.sample_mail = """From: admin-support@secure-apple-id.com
Subject: Final Notice: Your Apple ID is locked!
Dear User, We detected unauthorized login attempts. If you do not verify your credentials within 24 hours, your account will be permanently terminated. Click here: http://bit.ly/apple-verify-secure"""
        st.rerun()

# Handle sample mail state load
if "sample_mail" in st.session_state and not email_input:
    email_input = st.session_state.sample_mail

# 5. Analysis Trigger & Execution
if st.button("Analyze Threat Level", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Please enter your Google Gemini API Key in the sidebar to proceed.")
    elif not email_input.strip():
        st.warning("⚠️ Please paste an email body or header to analyze.")
    else:
        with st.spinner("🤖 AI Agent is scanning headers, searching for urgency traps, and evaluating risk..."):
            try:
                # Call backend agent logic with the 3.5-flash model we updated
                result = analyze_email(email_input, api_key)
                
                st.divider()
                st.subheader("📊 Threat Assessment Results")
                
                # Display metrics columns
                m_col1, m_col2, m_col3 = st.columns(3)
                
                with m_col1:
                    st.metric(label="Calculated Risk Score", value=f"{result.risk_score} / 100")
                with m_col2:
                    st.metric(label="Assigned Risk Tier", value=result.risk_level)
                with m_col3:
                    st.metric(label="Detection Engine", value="Gemini + LangChain")
                
                # Visual Progress Bar for Risk Score
                st.progress(result.risk_score / 100)
                
                # Dynamic visual alert banner based on level
                if result.risk_level == "CRITICAL":
                    st.error(f"🚨 **CRITICAL THREAT DETECTED:** This email exhibits high probability of a targeted phishing attack. Do not interact.")
                elif result.risk_level == "HIGH":
                    st.warning(f"⚠️ **HIGH RISK WARNING:** Suspicious indicators found. Verify sender identity independently.")
                elif result.risk_level == "MEDIUM":
                    st.info(f"⚡ **MEDIUM RISK:** Exercise caution. Inspect links and language carefully.")
                else:
                    st.success(f"✅ **LOW RISK:** The email appears legitimate, but maintain standard vigilance.")
                
                # Detailed breakdown using tabs or clean expanders
                tab1, tab2, tab3 = st.tabs(["🔍 Header & Spoofing", "📝 Content Analysis", "💡 Recommended Action"])
                
                with tab1:
                    st.write(result.header_analysis)
                with tab2:
                    st.write(result.body_analysis)
                with tab3:
                    st.success(result.recommendation)
                    
            except Exception as e:
                st.error(f"An error occurred during analysis: {e}")
