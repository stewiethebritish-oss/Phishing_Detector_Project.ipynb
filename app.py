import streamlit as st
from detector import analyze_email

# 1. Page Configuration & Styling
st.set_page_config(
    page_title="Multi-Channel Threat Detector", 
    page_icon="🛡️", 
    layout="wide"
)

# Custom CSS injection for the neon/cyber styling
st.markdown("""
    <style>
    /* Default app text color and pure black background */
    .stApp {
        color: #00FF66;
        background-color: #000000 !important;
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
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] div {
        color: #FFFFFF !important;
    }
    .centered-title {
        text-align: center;
        font-size: 56px !important;
        font-weight: 900;
        color: #00FF66 !important;
        margin-bottom: 0px;
        line-height: 1.1;
    }
    .centered-subtitle {
        text-align: center;
        font-size: 22px !important;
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
    /* Style secondary buttons in sidebar */
    .stButton > button[kind="secondary"] {
        background-color: #222222 !important;
        color: #00FF66 !important;
        border: 1px solid #00FF66 !important;
    }
    .stButton > button[kind="secondary"]:hover {
        background-color: #00FF66 !important;
        color: #000000 !important;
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

# Initialize Session State for dynamic inputs
if "input_text" not in st.session_state:
    st.session_state.input_text = ""

# 2. Header Section
st.markdown('<p class="centered-title">🛡️ AI Phishing & Threat Detector Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="centered-subtitle">Powered by LangChain, Google Gemini, and Pydantic Structured Outputs</p>', unsafe_allow_html=True)

# 3. Sidebar Configuration
with st.sidebar:
    st.image("https://img.icons8.com/color/96/cyber-security.png", width=80)
    st.header("Control Panel")
    try:
        default_api_key = st.secrets.get("GEMINI_API_KE", "")
    except Exception:
        default_api_key = ""

    api_key = st.text_input(
        "Enter Gemini API Key",
        value=default_api_key,
        type="password",
        help="Loaded from Streamlit secrets if configured, or paste your key here.",
    )
    
    st.divider()
    
    # Selection for different threat types
    st.markdown("### 📡 Select Threat Channel")
    input_type = st.radio("Choose what to analyze:", ["Email", "SMS", "URL/Link"], label_visibility="collapsed")
    
    # Dynamic Sample Loader
    if st.button(f"Load Demo {input_type}"):
        if input_type == "Email":
            st.session_state.input_text = """From: admin-support@secure-apple-id.com\nSubject: Final Notice: Your Apple ID is locked!\n\nDear User, We detected unauthorized login attempts. If you do not verify your credentials within 24 hours, your account will be permanently terminated. Click here: http://bit.ly/apple-verify-secure"""
        elif input_type == "SMS":
            st.session_state.input_text = "URGENT: Your package from USPS is currently on hold due to missing address info. Click the link to update your details to avoid return: http://usps-tracking-auth.com/update"
        elif input_type == "URL/Link":
            st.session_state.input_text = "http://www.paypal-update-security-alert-center.com/login.php?session=847583"
        st.rerun()

    st.divider()
    st.markdown("### 📌 Threat Tiers Guide")
    st.markdown("🚨 **CRITICAL** (70-100)")
    st.markdown("⚠️ **HIGH** (50-69)")
    st.markdown("⚡ **MEDIUM** (30-49)")
    st.markdown("✅ **LOW** (0-29)")

# 4. Main Interface Layout
col1, col2 = st.columns([2, 1])

with col1:
    labels = {
        "Email": "Paste Raw Email Content (Headers & Body):",
        "SMS": "Paste Suspicious SMS Text Message:",
        "URL/Link": "Paste Suspicious URL / Link:"
    }
    placeholders = {
        "Email": "From: security@bank.com\nSubject: URGENT...",
        "SMS": "Your account has been locked. Click here...",
        "URL/Link": "https://suspicious-website.com"
    }
    
    user_input = st.text_area(
        labels[input_type], 
        value=st.session_state.input_text,
        height=280,
        placeholder=placeholders[input_type]
    )

    # Sync user typing back to session state
    if user_input != st.session_state.input_text:
        st.session_state.input_text = user_input

with col2:
    st.markdown("### 🔍 Quick Instructions")
    st.markdown("1. Enter your API key in the sidebar.")
    st.markdown("2. Choose your input channel type.")
    st.markdown("3. Paste the suspicious text or link.")
    st.markdown("4. Click analyze to trigger the AI agent workflow.")

# 5. Analysis Trigger & Execution
if st.button("Analyze Threat Level", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Please enter your Google Gemini API Key in the sidebar to proceed.")
    elif not user_input.strip():
        st.warning(f"⚠️ Please paste an {input_type} to analyze.")
    else:
        with st.spinner("🤖 AI Agent is inspecting data, searching for urgency traps, and evaluating risk..."):
            try:
                # Add context for the backend LLM so it processes Email, SMS, or Link properly
                backend_context = f"[{input_type} Analysis]\n\n{user_input}"
                
                # Call backend agent logic
                result = analyze_email(backend_context, api_key)
                
                st.divider()
                st.subheader("📊 Threat Assessment Results")
                
                # Display metrics columns
                m_col1, m_col2, m_col3 = st.columns(3)
                
                with m_col1:
                    st.metric(label="Calculated Risk Score", value=f"{result.risk_score} / 100")
                with m_col2:
                    st.metric(label="Assigned Risk Tier", value=result.risk_level)
                with m_col3:
                    st.metric(label="Target Channel", value=input_type)
                
                # Visual Progress Bar for Risk Score
                st.progress(result.risk_score / 100)
                
                # Dynamic visual alert banner based on level
                if result.risk_level == "CRITICAL":
                    st.error(f"🚨 **CRITICAL THREAT DETECTED:** This {input_type} exhibits high probability of a targeted phishing attack. Do not interact.")
                elif result.risk_level == "HIGH":
                    st.warning(f"⚠️ **HIGH RISK WARNING:** Suspicious indicators found. Verify source identity independently.")
                elif result.risk_level == "MEDIUM":
                    st.info(f"⚡ **MEDIUM RISK:** Exercise caution. Inspect links and language carefully.")
                else:
                    st.success(f"✅ **LOW RISK:** The {input_type} appears legitimate, but maintain standard vigilance.")
                
                # Detailed breakdown using tabs
                tab1, tab2, tab3 = st.tabs(["🔍 Source & Structure", "📝 Content Analysis", "💡 Recommended Action"])
                
                with tab1:
                    st.write(result.header_analysis)
                with tab2:
                    st.write(result.body_analysis)
                with tab3:
                    st.success(result.recommendation)
                    
            except Exception as e:
                st.error(f"An error occurred during analysis: {e}")
