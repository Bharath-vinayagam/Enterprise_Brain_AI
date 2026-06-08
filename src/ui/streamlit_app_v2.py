import streamlit as st
import sys
import os
from datetime import datetime
import json

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            ".."
        )
    )
)

from src.rag.rag_pipeline import ask_question


# ============================================
# PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Enterprise Brain AI - AWS Intelligence Platform",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================
# CUSTOM CSS STYLING
# ============================================

st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Container */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0;
    }
    
    /* Glassmorphism Card */
    .glass-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.3);
        margin-bottom: 20px;
    }
    
    /* Header Styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 40px;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
    }
    
    .main-header h1 {
        font-size: 3em;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
    }
    
    .main-header p {
        font-size: 1.2em;
        margin-top: 10px;
        opacity: 0.95;
    }
    
    /* Chat Message Styling */
    .stChatMessage {
        background: rgba(255, 255, 255, 0.9) !important;
        border-radius: 15px !important;
        padding: 20px !important;
        margin: 10px 0 !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1) !important;
    }
    
    /* User Message */
    .stChatMessage[data-testid="user-message"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
    }
    
    /* Assistant Message */
    .stChatMessage[data-testid="assistant-message"] {
        background: rgba(255, 255, 255, 0.95) !important;
        border-left: 4px solid #667eea;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    /* Metric Cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.2);
        margin: 10px 0;
    }
    
    .metric-value {
        font-size: 2.5em;
        font-weight: 700;
        color: white;
    }
    
    .metric-label {
        font-size: 0.9em;
        opacity: 0.8;
        color: white;
    }
    
    /* Service Badge */
    .service-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
        margin: 5px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
    }
    
    /* Source Citation */
    .source-citation {
        background: rgba(102, 126, 234, 0.1);
        border-left: 3px solid #667eea;
        padding: 10px 15px;
        margin: 10px 0;
        border-radius: 5px;
        font-size: 0.9em;
    }
    
    /* Button Styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 30px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
    }
    
    /* Input Styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #667eea;
        padding: 12px;
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px 10px 0 0;
        padding: 15px 30px;
        font-weight: 600;
        border: none;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Info Box */
    .info-box {
        background: rgba(102, 126, 234, 0.1);
        border-radius: 10px;
        padding: 15px;
        margin: 15px 0;
        border-left: 4px solid #667eea;
    }
    
    /* Stats Container */
    .stats-container {
        display: flex;
        justify-content: space-around;
        flex-wrap: wrap;
        margin: 20px 0;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Scrollbar Styling */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ============================================
# SESSION STATE INITIALIZATION
# ============================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "total_questions" not in st.session_state:
    st.session_state.total_questions = 0

if "selected_service" not in st.session_state:
    st.session_state.selected_service = "All Services"

if "theme" not in st.session_state:
    st.session_state.theme = "dark"


# ============================================
# SIDEBAR
# ============================================

with st.sidebar:
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Logo and Title
    st.markdown("""
        <div style='text-align: center; padding: 20px;'>
            <h1 style='font-size: 2.5em; margin: 0;'>🧠</h1>
            <h2 style='margin: 10px 0;'>Enterprise Brain</h2>
            <p style='opacity: 0.8; font-size: 0.9em;'>AWS Intelligence Platform</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Session Stats
    st.markdown("### 📊 Session Statistics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{st.session_state.total_questions}</div>
                <div class='metric-label'>Questions</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{len(st.session_state.messages)}</div>
                <div class='metric-label'>Messages</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # AWS Services Filter
    st.markdown("### 🔧 AWS Services")
    
    services = [
        "All Services",
        "S3",
        "EC2",
        "Lambda",
        "IAM",
        "Bedrock",
        "VPC",
        "RDS",
        "DynamoDB",
        "SageMaker",
        "Well-Architected"
    ]
    
    st.session_state.selected_service = st.selectbox(
        "Filter by Service",
        services,
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Quick Actions
    st.markdown("### ⚡ Quick Actions")
    
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.total_questions = 0
        st.rerun()
    
    if st.button("📥 Export Conversation", use_container_width=True):
        if st.session_state.messages:
            export_data = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "conversation": st.session_state.messages
            }
            st.download_button(
                "Download JSON",
                data=json.dumps(export_data, indent=2),
                file_name=f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json",
                use_container_width=True
            )
        else:
            st.info("No conversation to export")
    
    st.markdown("---")
    
    # System Info
    st.markdown("### ℹ️ System Info")
    st.markdown("""
        <div style='font-size: 0.85em; opacity: 0.8;'>
            <p>🔹 <b>Model:</b> Gemini 3.1</p>
            <p>🔹 <b>Embeddings:</b> BGE Base</p>
            <p>🔹 <b>Vector DB:</b> ChromaDB</p>
            <p>🔹 <b>Search:</b> Hybrid + Rerank</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
        <div style='text-align: center; font-size: 0.8em; opacity: 0.6; margin-top: 50px;'>
            <p>© 2024 Enterprise Brain AI</p>
            <p>Version 2.0.0</p>
        </div>
    """, unsafe_allow_html=True)


# ============================================
# MAIN CONTENT
# ============================================

# Header
st.markdown("""
    <div class='main-header'>
        <h1>🧠 Enterprise Brain AI</h1>
        <p>Your Intelligent AWS Documentation Assistant</p>
    </div>
""", unsafe_allow_html=True)


# Tabs
tab1, tab2, tab3 = st.tabs(["💬 Chat Assistant", "📚 Knowledge Base", "📈 Analytics"])


# ============================================
# TAB 1: CHAT ASSISTANT
# ============================================

with tab1:
    
    # Welcome Message
    if len(st.session_state.messages) == 0:
        st.markdown("""
            <div class='glass-card'>
                <h3>👋 Welcome to Enterprise Brain AI</h3>
                <p>I'm your intelligent AWS documentation assistant, powered by advanced RAG technology.</p>
                
                <h4>🚀 What I Can Do:</h4>
                <ul>
                    <li>Answer questions about AWS services (S3, EC2, Lambda, IAM, Bedrock, etc.)</li>
                    <li>Provide architectural guidance from Well-Architected Framework</li>
                    <li>Search across multiple AWS documentation sources</li>
                    <li>Maintain conversation context for follow-up questions</li>
                </ul>
                
                <h4>💡 Example Questions:</h4>
                <div style='background: rgba(102, 126, 234, 0.1); padding: 15px; border-radius: 10px; margin-top: 10px;'>
                    <p>• "How do I configure S3 bucket versioning?"</p>
                    <p>• "What are IAM best practices for production environments?"</p>
                    <p>• "Explain Lambda cold starts and how to minimize them"</p>
                    <p>• "What is the difference between EC2 and Lambda?"</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    # Display Chat Messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
            st.markdown(message["content"])
            
            # Add timestamp
            if "timestamp" in message:
                st.caption(f"⏰ {message['timestamp']}")
    
    # Chat Input
    prompt = st.chat_input("Ask me anything about AWS...", key="chat_input")
    
    if prompt:
        
        # Add service filter to question if selected
        effective_prompt = prompt
        if st.session_state.selected_service != "All Services":
            effective_prompt = f"{prompt} (focus on {st.session_state.selected_service})"
        
        # User Message
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "timestamp": timestamp
        })
        
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
            st.caption(f"⏰ {timestamp}")
        
        # Assistant Response
        with st.chat_message("assistant", avatar="🤖"):
            
            with st.spinner("🔍 Searching knowledge base..."):
                
                try:
                    answer = ask_question(effective_prompt)
                    
                    st.markdown(answer)
                    
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    st.caption(f"⏰ {timestamp}")
                    
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "timestamp": timestamp
                    })
                    
                    st.session_state.total_questions += 1
                    
                except Exception as e:
                    error_msg = f"⚠️ An error occurred: {str(e)}"
                    st.error(error_msg)
                    
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_msg,
                        "timestamp": datetime.now().strftime("%H:%M:%S")
                    })


# ============================================
# TAB 2: KNOWLEDGE BASE
# ============================================

with tab2:
    
    st.markdown("""
        <div class='glass-card'>
            <h2>📚 Knowledge Base Overview</h2>
            <p>Our AI is trained on comprehensive AWS documentation covering multiple services and frameworks.</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Service Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class='glass-card'>
                <h3>☁️ Core Services</h3>
                <span class='service-badge'>S3</span>
                <span class='service-badge'>EC2</span>
                <span class='service-badge'>VPC</span>
                <span class='service-badge'>IAM</span>
                <p style='margin-top: 15px; font-size: 0.9em;'>
                    Foundational AWS services for compute, storage, networking, and security.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='glass-card'>
                <h3>⚡ Serverless</h3>
                <span class='service-badge'>Lambda</span>
                <span class='service-badge'>Bedrock</span>
                <p style='margin-top: 15px; font-size: 0.9em;'>
                    Modern serverless computing and AI/ML services for scalable applications.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class='glass-card'>
                <h3>🗄️ Databases</h3>
                <span class='service-badge'>RDS</span>
                <span class='service-badge'>DynamoDB</span>
                <p style='margin-top: 15px; font-size: 0.9em;'>
                    Managed database solutions for relational and NoSQL workloads.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Documentation Sources
    st.markdown("""
        <div class='glass-card'>
            <h3>📖 Documentation Sources</h3>
            <div style='margin-top: 20px;'>
                <div class='source-citation'>
                    <strong>📘 AWS Well-Architected Framework</strong><br>
                    Best practices for building secure, high-performing, resilient, and efficient infrastructure.
                </div>
                <div class='source-citation'>
                    <strong>📙 Service User Guides</strong><br>
                    Comprehensive documentation for S3, EC2, Lambda, IAM, Bedrock, VPC, RDS, and more.
                </div>
                <div class='source-citation'>
                    <strong>📗 Security Best Practices</strong><br>
                    AWS security guidelines and recommendations for protecting your cloud resources.
                </div>
                <div class='source-citation'>
                    <strong>📕 Cloud Adoption Framework</strong><br>
                    Guidance for organizations moving to the cloud with AWS.
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)


# ============================================
# TAB 3: ANALYTICS
# ============================================

with tab3:
    
    st.markdown("""
        <div class='glass-card'>
            <h2>📈 Usage Analytics</h2>
        </div>
    """, unsafe_allow_html=True)
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class='glass-card' style='text-align: center;'>
                <h1 style='color: #667eea; margin: 0;'>""" + str(st.session_state.total_questions) + """</h1>
                <p style='margin: 5px 0; font-weight: 600;'>Total Questions</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='glass-card' style='text-align: center;'>
                <h1 style='color: #667eea; margin: 0;'>""" + str(len(st.session_state.messages)) + """</h1>
                <p style='margin: 5px 0; font-weight: 600;'>Total Messages</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        avg_length = sum(len(m["content"]) for m in st.session_state.messages if m["role"] == "assistant") // max(1, sum(1 for m in st.session_state.messages if m["role"] == "assistant"))
        st.markdown("""
            <div class='glass-card' style='text-align: center;'>
                <h1 style='color: #667eea; margin: 0;'>""" + str(avg_length) + """</h1>
                <p style='margin: 5px 0; font-weight: 600;'>Avg Response Length</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div class='glass-card' style='text-align: center;'>
                <h1 style='color: #667eea; margin: 0;'>""" + st.session_state.selected_service + """</h1>
                <p style='margin: 5px 0; font-weight: 600;'>Active Filter</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Recent Activity
    if st.session_state.messages:
        st.markdown("""
            <div class='glass-card'>
                <h3>🕐 Recent Activity</h3>
            </div>
        """, unsafe_allow_html=True)
        
        recent_messages = st.session_state.messages[-10:]
        
        for msg in reversed(recent_messages):
            role_emoji = "👤" if msg["role"] == "user" else "🤖"
            role_label = "You" if msg["role"] == "user" else "Assistant"
            
            content_preview = msg["content"][:100] + "..." if len(msg["content"]) > 100 else msg["content"]
            timestamp = msg.get("timestamp", "N/A")
            
            st.markdown(f"""
                <div class='glass-card' style='padding: 15px; margin: 10px 0;'>
                    <strong>{role_emoji} {role_label}</strong> - {timestamp}<br>
                    <span style='opacity: 0.8; font-size: 0.9em;'>{content_preview}</span>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No activity yet. Start chatting to see analytics!")


# ============================================
# FOOTER
# ============================================

st.markdown("<br><br>", unsafe_allow_html=True)
