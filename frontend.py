"""
AI Legal Research and Writing Assistant - Frontend (Streamlit)
User interface for uploading case documents and viewing legal analysis
"""

import streamlit as st
import requests
import time
from io import BytesIO

# ============================================
# PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="⚖️ Legal AI Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional legal theme
st.markdown("""
    <style>
    .main-title {
        color: #1e3a5f;
        font-size: 2.5em;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }
    .subtitle {
        color: #576275;
        font-size: 1.1em;
        text-align: center;
        margin-bottom: 30px;
    }
    .section-header {
        color: #1e3a5f;
        border-bottom: 3px solid #d4a574;
        padding-bottom: 10px;
        margin-top: 20px;
        margin-bottom: 15px;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .disclaimer {
        background-color: #fff3cd;
        color: #856404;
        padding: 15px;
        border-radius: 5px;
        margin-top: 20px;
        font-style: italic;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================
# BACKEND CONFIGURATION
# ============================================

BACKEND_URL = "http://127.0.0.1:8000"

def check_backend_connection():
    """Check if backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/", timeout=2)
        return response.status_code == 200
    except:
        return False


def send_analysis_request(file, analysis_type: str = "full"):
    """
    Send file to backend for analysis
    
    Args:
        file: Uploaded file object
        analysis_type: Type of analysis to perform
        
    Returns:
        dict: Response from backend
    """
    try:
        files = {"file": file}
        params = {"analysis_type": analysis_type}
        
        response = requests.post(
            f"{BACKEND_URL}/analyze",
            files=files,
            params=params,
            timeout=120
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            error_detail = response.json().get("detail", "Unknown error")
            return {"status": "error", "message": error_detail}
    
    except requests.exceptions.Timeout:
        return {"status": "error", "message": "Request timed out. Analysis took too long."}
    except requests.exceptions.ConnectionError:
        return {"status": "error", "message": "Cannot connect to backend. Make sure it's running."}
    except Exception as e:
        return {"status": "error", "message": str(e)}


# ============================================
# PAGE HEADER
# ============================================

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown('<div class="main-title">⚖️ AI Legal Research Assistant</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Advanced Case Analysis & Legal Brief Generation</div>',
    unsafe_allow_html=True
)

# Check backend connection
if not check_backend_connection():
    st.error(
        "⚠️ **Backend Server Not Running**\n\n"
        "Please start the backend server first:\n"
        "```\npython backend.py\n```"
    )
    st.stop()

st.success("✅ Backend connected and ready")

# ============================================
# SIDEBAR
# ============================================

st.sidebar.markdown("### 📋 Instructions")
st.sidebar.info(
    """
    **How to use:**
    1. Upload a legal case document (PDF)
    2. Select analysis type
    3. Click 'Generate Analysis'
    4. Review structured legal output
    5. Download report if needed
    
    **Supported formats:** PDF
    """
)

st.sidebar.markdown("### 🎯 Analysis Types")
st.sidebar.markdown(
    """
    - **Full Analysis**: Complete legal brief with all sections
    - **Summary Only**: Case summary and legal brief
    - **Arguments Only**: Plaintiff and defendant arguments
    """
)

# ============================================
# MAIN CONTENT AREA
# ============================================

st.markdown('<div class="section-header">📤 Upload Case Document</div>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    uploaded_file = st.file_uploader(
        "Drag and drop your PDF file here or click to browse",
        type=["pdf"],
        help="Upload a legal case document in PDF format"
    )

with col2:
    st.write("")
    st.write("")
    analysis_type = st.selectbox(
        "Analysis Type",
        ["full", "summary", "arguments"],
        format_func=lambda x: {
            "full": "📄 Full Analysis",
            "summary": "📝 Summary Only",
            "arguments": "⚔️ Arguments Only"
        }[x],
        help="Select the type of analysis to generate"
    )

# ============================================
# ANALYSIS SECTION
# ============================================

if uploaded_file is not None:
    st.markdown('<div class="section-header">🔍 Generating Analysis</div>', unsafe_allow_html=True)
    
    # Create columns for action buttons
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        analyze_button = st.button(
            "🚀 Generate Analysis",
            key="analyze_btn",
            use_container_width=True
        )
    
    with col2:
        clear_button = st.button(
            "🔄 Clear",
            key="clear_btn",
            use_container_width=True
        )
    
    if clear_button:
        st.rerun()
    
    if analyze_button:
        # Show progress
        progress_placeholder = st.empty()
        status_placeholder = st.empty()
        
        with progress_placeholder.container():
            st.write("⏳ Analyzing case document...")
            progress_bar = st.progress(0)
        
        # Send to backend
        result = send_analysis_request(uploaded_file, analysis_type)
        
        progress_bar.progress(50)
        status_placeholder.write("Processing with AI...")
        
        progress_bar.progress(100)
        
        # Display results
        if result.get("status") == "success":
            progress_placeholder.empty()
            status_placeholder.empty()
            
            st.markdown(
                '<div class="success-message">✅ Analysis Complete!</div>',
                unsafe_allow_html=True
            )
            
            # Display analysis results
            st.markdown('<div class="section-header">📋 Legal Analysis Results</div>', unsafe_allow_html=True)
            
            # Create tabs for different sections
            tab1, tab2, tab3, tab4 = st.tabs([
                "📄 Full Report",
                "📊 Summary",
                "✨ Key Points",
                "📥 Export"
            ])
            
            with tab1:
                st.markdown("### Complete Legal Analysis")
                st.markdown(result["result"])
            
            with tab2:
                st.markdown("### Analysis Overview")
                st.info(f"Document Length: {result['text_length']} characters")
                st.info(f"Analysis Type: {result['analysis_type'].upper()}")
                
                # Extract and display first few lines as summary
                lines = result["result"].split('\n')[:20]
                st.markdown('\n'.join(lines))
            
            with tab3:
                st.markdown("### Key Sections in This Analysis")
                sections = [
                    "✓ Case Summary",
                    "✓ Legal Brief (IRAC)",
                    "✓ Legal Arguments",
                    "✓ Precedent Analysis",
                    "✓ Statutory Law Analysis",
                    "✓ Strategic Recommendations",
                    "✓ Legal Citations",
                    "✓ Risk Assessment"
                ]
                
                for section in sections:
                    st.write(section)
            
            with tab4:
                st.markdown("### Download Report")
                
                # Generate downloadable content
                report_text = f"""
LEGAL ANALYSIS REPORT
Generated by AI Legal Research Assistant

================================
CASE ANALYSIS
================================

{result['result']}

================================
DISCLAIMER
================================
This analysis is generated by AI for research purposes only.
It is not a substitute for professional legal advice.
Consult with a qualified attorney for legal matters.
"""
                
                st.download_button(
                    label="📥 Download as Text",
                    data=report_text,
                    file_name="legal_analysis.txt",
                    mime="text/plain",
                    use_container_width=True
                )
                
                st.info("Report downloaded as plain text file.")
        
        else:
            progress_placeholder.empty()
            status_placeholder.empty()
            
            error_message = result.get("message", "Unknown error occurred")
            st.markdown(
                f'<div class="error-message">❌ Error: {error_message}</div>',
                unsafe_allow_html=True
            )
            st.error("Analysis failed. Please check your file and try again.")

# ============================================
# DISCLAIMER & INFO
# ============================================

st.markdown('<hr>', unsafe_allow_html=True)

st.markdown(
    '<div class="disclaimer">'
    '<strong>⚖️ Important Disclaimer:</strong><br>'
    'This AI Legal Research Assistant is designed for legal research and analysis assistance only. '
    'The generated analysis is not legal advice and should not be relied upon as a substitute for '
    'professional legal counsel. Always consult with a qualified attorney for legal matters. '
    'The accuracy and completeness of the analysis depend on the quality and completeness of the '
    'uploaded document. Use responsibly.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown('<hr>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.caption("🔗 Backend: FastAPI")
with col2:
    st.caption("🤖 AI Model: GPT-4 Turbo")
with col3:
    st.caption("Version: 1.0")
