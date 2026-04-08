"""
AI Legal Research and Writing Assistant - Frontend (Streamlit)
Modern, professional UI for legal case analysis
"""

import streamlit as st
import requests
import time
from io import StringIO

# Page configuration
st.set_page_config(
    page_title="⚖️ Legal AI Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional legal theme
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        margin: 0;
        font-size: 2.5em;
    }
    .main-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1em;
        opacity: 0.9;
    }
    .section-header {
        color: #2c3e50;
        border-bottom: 3px solid #667eea;
        padding-bottom: 0.5rem;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .upload-box {
        background-color: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        border: 2px dashed #667eea;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
        border-left: 5px solid #28a745;
    }
    .warning-box {
        background-color: #fff3cd;
        color: #856404;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
        border-left: 5px solid #ffc107;
    }
    .result-section {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .btn-group {
        display: flex;
        gap: 1rem;
        margin: 1rem 0;
        flex-wrap: wrap;
    }
    </style>
""", unsafe_allow_html=True)

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000"

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:
    st.title("📋 Guide")
    st.markdown("""
    ### How to Use
    
    1. **Upload PDF** - Select a legal case document
    2. **Choose Analysis Type**:
       - 📄 Full Analysis (all sections)
       - 📝 Summary (case + brief)
       - ⚔️ Arguments (arguments + strategy)
    3. **Click Analyze**
    4. **Review Results**
    5. **Download Report**
    
    ### What Gets Analyzed
    
    ✓ Case Summary  
    ✓ Legal Brief (IRAC)  
    ✓ Arguments  
    ✓ Precedents  
    ✓ Statutes  
    ✓ Strategy  
    ✓ Risk Level  
    
    ### Requirements
    
    - PDF file with readable text
    - OpenAI API key set
    - Backend server running
    """)
    
    st.divider()
    
    st.markdown("""
    ### Get Started
    
    1. Get API key: [OpenAI Platform](https://platform.openai.com)
    2. Install: `pip install -r requirements.txt`
    3. Set key: `$env:OPENAI_API_KEY = "key"`
    4. Run: `python backend.py`
    5. Run: `streamlit run app.py`
    """)

# ============================================
# MAIN HEADER
# ============================================

st.markdown("""
    <div class="main-header">
        <h1>⚖️ AI Legal Research Assistant</h1>
        <p>Advanced case analysis powered by GPT-4 Turbo</p>
    </div>
""", unsafe_allow_html=True)

# Check backend connection
try:
    response = requests.get(f"{BACKEND_URL}/", timeout=2)
    backend_ok = response.status_code == 200
except:
    backend_ok = False

if not backend_ok:
    st.error(
        "🔴 **Backend Server Not Running**\n\n"
        "Please start the backend server:\n"
        "```\npython backend.py\n```"
    )
    st.stop()

st.markdown('<div class="success-box">🟢 <b>Backend Connected</b> - Ready to analyze</div>', unsafe_allow_html=True)

# ============================================
# FILE UPLOAD SECTION
# ============================================

st.markdown("### 📤 Upload Case Document")

col1, col2 = st.columns([3, 1])

with col1:
    uploaded_file = st.file_uploader(
        "Select a PDF file",
        type=["pdf"],
        help="Upload a legal case document in PDF format"
    )

with col2:
    st.write("")
    st.write("")
    st.write("")

if uploaded_file is not None:
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        st.write(f"**File:** {uploaded_file.name}")
    with col2:
        st.write(f"**Size:** {uploaded_file.size / 1024:.1f} KB")
    with col3:
        st.write("")

# ============================================
# ANALYSIS TYPE SELECTION
# ============================================

if uploaded_file is not None:
    st.markdown("### 🎯 Analysis Type")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        btn_full = st.button(
            "📄 Full Analysis",
            use_container_width=True,
            help="Case Summary + Brief + Arguments + Precedents + Statutes + Strategy + Risk"
        )
    
    with col2:
        btn_summary = st.button(
            "📝 Summary Only",
            use_container_width=True,
            help="Case Summary + Legal Brief"
        )
    
    with col3:
        btn_arguments = st.button(
            "⚔️ Arguments & Strategy",
            use_container_width=True,
            help="Plaintiff/Defendant Arguments + Strategic Recommendations"
        )
    
    # Determine which analysis type was clicked
    analysis_type = "full"
    if btn_summary:
        analysis_type = "summary"
    elif btn_arguments:
        analysis_type = "arguments"
    
    # ============================================
    # ANALYSIS EXECUTION
    # ============================================
    
    if btn_full or btn_summary or btn_arguments:
        st.divider()
        
        # Create placeholder for results
        result_placeholder = st.empty()
        
        with result_placeholder.container():
            st.write("⏳ **Processing case document...**")
            progress_bar = st.progress(0)
            status_text = st.empty()
        
        try:
            # Update progress
            progress_bar.progress(25)
            status_text.write("Extracting text from PDF...")
            time.sleep(0.3)
            
            # Send to backend
            progress_bar.progress(50)
            status_text.write(f"Sending to AI for {analysis_type} analysis...")
            time.sleep(0.3)
            
            files = {"file": uploaded_file}
            params = {"analysis_type": analysis_type}
            
            response = requests.post(
                f"{BACKEND_URL}/analyze",
                files=files,
                params=params,
                timeout=180
            )
            
            progress_bar.progress(75)
            status_text.write("Structuring results...")
            time.sleep(0.3)
            
            # Handle response
            if response.status_code == 200:
                result = response.json()
                
                if result.get("status") == "success":
                    progress_bar.progress(100)
                    status_text.write("✅ Analysis complete!")
                    time.sleep(0.5)
                    
                    # Clear progress indicators
                    result_placeholder.empty()
                    
                    # Display success message
                    st.markdown(
                        '<div class="success-box">✅ <b>Analysis Complete!</b> - Results displayed below</div>',
                        unsafe_allow_html=True
                    )
                    
                    # ============================================
                    # DISPLAY RESULTS IN TABS
                    # ============================================
                    
                    analysis_text = result.get("analysis", "")
                    
                    tab1, tab2, tab3 = st.tabs([
                        "📋 Full Report",
                        "📊 Summary View",
                        "📥 Download"
                    ])
                    
                    with tab1:
                        st.markdown("### Complete Legal Analysis")
                        st.markdown(analysis_text)
                    
                    with tab2:
                        st.markdown("### Analysis Summary")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Document Length", f"{result.get('doc_length', 0):,} characters")
                        with col2:
                            st.metric("Analysis Type", result.get('analysis_type', 'full').upper())
                        
                        # Show first part of analysis
                        lines = analysis_text.split('\n')[:50]
                        preview = '\n'.join(lines)
                        st.markdown(preview)
                        st.info("👉 See 'Full Report' tab for complete analysis")
                    
                    with tab3:
                        st.markdown("### Download Report")
                        
                        report_content = f"""
LEGAL ANALYSIS REPORT
{'='*50}

Analysis Type: {result.get('analysis_type', 'full').upper()}
Document Length: {result.get('doc_length', 0):,} characters
Analysis Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}

{'='*50}

{analysis_text}

{'='*50}

DISCLAIMER
{'='*50}

This analysis is generated by AI for legal research purposes only.
It is NOT a substitute for professional legal advice.
Always consult with a qualified attorney for legal matters.

Generated by: AI Legal Research Assistant v1.0
"""
                        
                        st.download_button(
                            label="📥 Download as Text",
                            data=report_content,
                            file_name=f"legal_analysis_{int(time.time())}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                        
                        st.success("✅ Click above to download your analysis report")
                
                else:
                    result_placeholder.empty()
                    st.error(f"❌ Error: {result.get('message', 'Unknown error')}")
            
            else:
                result_placeholder.empty()
                try:
                    error_payload = response.json()
                    error_message = error_payload.get("message") or error_payload.get("detail") or response.text
                except Exception:
                    error_message = response.text
                st.error(f"❌ Server Error {response.status_code}: {error_message}")
        
        except requests.exceptions.Timeout:
            result_placeholder.empty()
            st.error("❌ Request timed out. The document may be too large. Try a shorter document.")
        
        except requests.exceptions.ConnectionError:
            result_placeholder.empty()
            st.error(
                "❌ Cannot connect to backend server.\n\n"
                "Make sure it's running:\n"
                "```\npython backend.py\n```"
            )
        
        except Exception as e:
            result_placeholder.empty()
            st.error(f"❌ Error: {str(e)}")

# ============================================
# FOOTER & DISCLAIMER
# ============================================

st.divider()

st.markdown("""
    <div class="warning-box">
        <b>⚖️ Important Disclaimer</b><br>
        This tool is for legal research and educational purposes only. 
        It is <b>NOT legal advice</b> and should not be relied upon as a substitute 
        for professional legal counsel. Always consult with a qualified attorney 
        for legal matters. The accuracy of the analysis depends on the quality 
        of the uploaded document.
    </div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.caption("🤖 AI Model: GPT-4 Turbo")
with col2:
    st.caption("⚡ Backend: FastAPI")
with col3:
    st.caption("🎨 Frontend: Streamlit")
with col4:
    st.caption("v1.0")
