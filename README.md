# ⚖️ AI Legal Research and Writing Assistant

An intelligent, full-stack web application that analyzes legal case documents using advanced AI (GPT-4 Turbo) to generate comprehensive legal briefs, arguments, and strategic recommendations.

**Perfect for hackathons, legal research, education, and case analysis.**

---

## ✨ Features

### 📊 7-Section Legal Analysis
- **Case Summary** - Overview of facts, background, and outcome
- **Legal Brief (IRAC)** - Issues, Rules, Application, Conclusion
- **Legal Arguments** - Plaintiff & defendant perspectives
- **Precedent Analysis** - Similar cases and relevance
- **Statutory Law** - Applicable laws and interpretation
- **Strategy** - Strengths, weaknesses, recommendations
- **Risk Assessment** - Low/Medium/High classification

### 🎯 Three Analysis Types
- **Full Analysis** - All 7 sections (comprehensive)
- **Summary Only** - Case summary + legal brief (fast)
- **Arguments & Strategy** - Arguments + recommendations (focused)

### 🎨 Modern UI
- Professional legal theme with gradient header
- Tabbed results display (Full Report, Summary, Download)
- Progress indicators and loading spinners
- Sidebar with instructions and guide
- Responsive design for all devices
- Dark/light theme support

### ⚡ High Performance
- GPT-4 Turbo for accurate legal analysis
- CORS-enabled FastAPI backend
- Optimized PDF text extraction
- Async API calls
- Easy deployment ready

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | FastAPI (Python) |
| **Frontend** | Streamlit |
| **AI** | OpenAI GPT-4 Turbo |
| **PDF Processing** | pdfplumber |
| **Server** | Uvicorn |
| **HTTP** | Requests library |

---

## 📁 Project Structure

```
hackthon/
├── backend.py              # FastAPI server with AI logic
├── app.py                  # Streamlit frontend UI
├── requirements.txt        # Python dependencies
├── START.md               # Quick start (read this first)
├── SETUP.md               # Detailed setup guide
├── README.md              # This file
├── .env.example           # API key template
└── .gitignore             # Git ignore rules
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key (free trial available)
- Windows, macOS, or Linux

### Installation (5 minutes)

**Step 1: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Step 2: Get OpenAI API Key**
1. Visit: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key

**Step 3: Set Environment Variable**

PowerShell:
```powershell
$env:OPENAI_API_KEY = "your-api-key-here"
```

Command Prompt:
```cmd
set OPENAI_API_KEY=your-api-key-here
```

Mac/Linux:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

**Step 4: Start Backend (Terminal 1)**
```bash
python backend.py
```

Wait for: `Uvicorn running on http://127.0.0.1:8000`

**Step 5: Start Frontend (Terminal 2)**
```bash
streamlit run app.py
```

Browser opens to `http://localhost:8501`

**Step 6: Upload & Analyze**
1. Upload a legal PDF document
2. Choose analysis type (Full, Summary, or Arguments)
3. Click button to analyze
4. Review results in tabs
5. Download report

---

## 🎯 Usage Guide

### How to Use the Application

1. **Upload PDF**
   - Click file uploader
   - Select a legal case document
   - Supports PDF format with readable text

2. **Choose Analysis Type**
   - 📄 **Full Analysis** - Complete 7-section briefing
   - 📝 **Summary Only** - Quick case summary + legal brief
   - ⚔️ **Arguments & Strategy** - Arguments + legal strategy

3. **Click Analysis Button**
   - Shows progress indicator
   - Displays status updates
   - Shows progress bar

4. **Review Results**
   - **Full Report Tab** - Complete analysis text
   - **Summary Tab** - Overview with key metrics
   - **Download Tab** - Save as text file

5. **Download Report**
   - Button in Download tab
   - Saves as timestamped text file
   - Includes disclaimer

### What Gets Analyzed

```
CASE SUMMARY
- Background
- Facts
- Outcome

LEGAL BRIEF (IRAC)
- Facts
- Issues
- Rules
- Application
- Conclusion

LEGAL ARGUMENTS
- Plaintiff position
- Defendant position

PRECEDENT ANALYSIS
- Similar cases
- Relevance
- Binding/persuasive

STATUTORY LAW
- Applicable laws
- How they apply

STRATEGY
- Strengths
- Weaknesses
- Recommendations

RISK ASSESSMENT
- Low / Medium / High
- Reasoning
```

---

## 🔧 How It Works

### Architecture

```
User Interface (Streamlit)
         ↓
Request with PDF
         ↓
FastAPI Backend
         ↓
PDF Text Extraction (pdfplumber)
         ↓
AI Processing (OpenAI GPT-4)
         ↓
Structured Legal Analysis
         ↓
Display Results (Tabs & Download)
```

### Analysis Flow

1. **User uploads PDF** via Streamlit interface
2. **Backend receives file** at `/analyze` endpoint
3. **Text extraction** using pdfplumber library
4. **Master prompt** sent to GPT-4 with case text
5. **AI generates** structured legal analysis
6. **Results returned** as JSON response
7. **Frontend displays** in formatted tabs
8. **User downloads** report as text file

### IRAC Methodology

The application uses the IRAC (Issues, Rules, Application, Conclusion) method:
- **Issues**: Identify key legal questions
- **Rules**: State applicable laws and principles
- **Application**: Apply rules to facts
- **Conclusion**: Determine legal outcome

---

## 📊 Analysis Sections Explained

### 1. Case Summary
Brief overview including background, timeline of events, key facts, and final judgment.

### 2. Legal Brief (IRAC)
Structured analysis using the IRAC method - the gold standard for legal analysis.

### 3. Legal Arguments
Presents arguments from both plaintiff and defendant perspectives with supporting logic.

### 4. Precedent Analysis
Identifies similar cases, explains relevance, and notes if precedents are binding or persuasive.

### 5. Statutory Law
Identifies applicable statutes and explains how they apply to the specific case.

### 6. Strategy
Provides unbiased analysis of case strengths, weaknesses, and recommended legal strategy.

### 7. Risk Assessment
Classifies case as Low/Medium/High risk with detailed reasoning.

---

## 🔑 API Reference

### Endpoints

**Health Check**
```
GET /
Response: {"status": "running", "message": "...", "version": "1.0"}
```

**Analyze Case**
```
POST /analyze
Parameters:
  - file (multipart): PDF file
  - analysis_type (query): "full", "summary", or "arguments"
Response: 
{
  "status": "success",
  "analysis": "...",
  "doc_length": 5000,
  "analysis_type": "full"
}
```

---

## ⚙️ Configuration

### Change AI Model

Edit `backend.py`:
```python
model="gpt-4-turbo"  # Options: gpt-4, gpt-3.5-turbo
```

### Adjust AI Parameters

Edit `backend.py`:
```python
temperature=0.7      # 0=deterministic, 1=creative
max_tokens=3500      # Response length
```

### Custom Analysis Types

Add in `backend.py`:
```python
elif analysis_type == "custom":
    prompt += "\n\nFOCUS: Your custom instructions here"
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Backend won't start | Check Python 3.8+ installed |
| API key error | Restart terminal after setting key |
| Cannot connect to backend | Ensure Terminal 1 running `python backend.py` |
| PDF not extracting | Use text-based PDF (not scanned images) |
| Analysis times out | Try shorter document |
| Port 8000 in use | Use different port or kill process |

See `SETUP.md` for detailed troubleshooting.

---

## 🔒 Security

### Best Practices
- Never commit API keys to git
- Use environment variables or .env file
- Add .env to .gitignore
- Rotate API keys regularly
- Don't share terminal sessions

### Privacy
- PDFs processed temporarily only
- No data stored on server
- Results deleted after download
- API communication via HTTPS

---

## 📈 Performance

### Speed Tips
1. Use smaller PDFs (5-10 pages)
2. Choose "Summary Only" for quick analysis
3. Use GPT-3.5 for faster results (edit backend.py)
4. Text-based PDFs work better

### Costs
- OpenAI API uses token-based pricing
- Typical analysis: $0.10 - $0.50
- Free trial credits: $5 initial
- Budget monitoring available in OpenAI dashboard

---

## 🎓 Educational Use

Perfect for:
- Law school students learning IRAC
- Paralegals studying case law
- Legal researchers
- Hackathon participants
- Learning FastAPI + Streamlit

---

## 🚀 Advanced Usage

### Using .env File

Create `.env`:
```
OPENAI_API_KEY=your-key-here
```

Update `backend.py`:
```python
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

Install: `pip install python-dotenv`

### Deployment Options

- **Local**: Run on own machine
- **Heroku**: Deploy backend to cloud
- **Streamlit Cloud**: Host frontend free
- **Docker**: Containerize application

### Custom Prompts

Modify `create_master_prompt()` function to customize legal analysis output.

---

## ⚠️ Important Disclaimers

### Legal Notice
- **NOT legal advice** - For research only
- **Educational purposes** - Information only
- **Consult attorneys** for legal matters
- **No attorney-client relationship** created
- **No warranty** on analysis accuracy

### Accuracy
- AI-generated content may contain errors
- Always verify citations
- Check case names and details
- Consult professional lawyer

---

## 📚 Learning Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com
- **Streamlit Docs**: https://docs.streamlit.io
- **OpenAI API**: https://platform.openai.com/docs
- **IRAC Method**: https://en.m.wikipedia.org/wiki/IRAC
- **pdfplumber**: https://github.com/jsvine/pdfplumber

---

## 🤝 Contributing

Found a bug? Have an idea? Feel free to:
1. Test the application
2. Report issues
3. Suggest improvements
4. Share feedback

---

## 📄 License

Created for hackathon purposes. Use responsibly and ethically.

---

## 👤 Support

**Quick Start**: Read `START.md`  
**Detailed Setup**: Read `SETUP.md`  
**Troubleshooting**: See SETUP.md section  

---

## 🎉 You're Ready!

1. Install: `pip install -r requirements.txt`
2. Set API key: `$env:OPENAI_API_KEY = "..."`
3. Terminal 1: `python backend.py`
4. Terminal 2: `streamlit run app.py`
5. Upload PDF and analyze!

**Questions?** Check the docs or try again from scratch.

---

**Built with ⚖️ for Legal Professionals, Students, and Developers**

*AI Legal Research Assistant v1.0 | April 2026*


