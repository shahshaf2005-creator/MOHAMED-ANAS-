# ⚖️ AI Legal Research Assistant - Complete Setup Guide

## 🎯 Overview

This is a full-stack legal analysis application with:
- **Backend**: FastAPI server with OpenAI integration
- **Frontend**: Modern Streamlit UI with professional design
- **AI**: GPT-4 Turbo for legal analysis
- **Processing**: PDF extraction and analysis

## ⚡ Quick Start (5 Minutes)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Get OpenAI API Key

1. Visit: https://platform.openai.com
2. Sign up or log in
3. Go to API keys section
4. Create new secret key
5. Copy the key

### Step 3: Set Environment Variable

**PowerShell (Windows):**
```powershell
$env:OPENAI_API_KEY = "your-api-key-here"
```

**Command Prompt (Windows):**
```cmd
set OPENAI_API_KEY=your-api-key-here
```

**macOS/Linux:**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

### Step 4: Start Backend (Terminal 1)

```bash
python backend.py
```

Wait for:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Step 5: Start Frontend (Terminal 2)

```bash
streamlit run app.py
```

Browser opens automatically to `http://localhost:8501`

### Step 6: Use the App

1. Upload a PDF legal document
2. Choose analysis type:
   - **📄 Full Analysis** - Complete 7-section analysis
   - **📝 Summary Only** - Case summary + legal brief
   - **⚔️ Arguments & Strategy** - Arguments + recommendations
3. Click button to analyze
4. Review results in tabs
5. Download report

---

## 🎯 Running in VS Code

### Setup (First Time Only)

1. **Open this folder in VS Code**
2. **Open integrated terminal** (Ctrl + `)
3. Run setup:
   ```bash
   pip install -r requirements.txt
   ```

### Daily Usage

1. **Open two terminals** (Ctrl + `) and click split icon
2. **Terminal 1 - Backend**:
   ```bash
   python backend.py
   ```
3. **Terminal 2 - Frontend**:
   ```bash
   streamlit run app.py
   ```
4. **Browser opens** automatically

---

## 📁 File Structure

```
hackthon/
├── backend.py              # FastAPI server with AI logic
├── app.py                  # Streamlit frontend UI
├── requirements.txt        # Python dependencies
├── SETUP.md               # This file
├── START.md               # Quick start guide
└── README.md              # Project overview
```

---

## 🔑 Understanding the Files

### backend.py
- **What it does**: Handles PDF uploads, extracts text, calls OpenAI API
- **Key functions**:
  - `extract_pdf_text()` - Extracts text from PDF
  - `create_master_prompt()` - Creates IRAC-based legal prompt
  - `analyze_case()` - Calls OpenAI GPT-4
  - `/analyze` endpoint - Receives PDFs, returns analysis

### app.py
- **What it does**: Web interface where users upload PDFs and view results
- **Key features**:
  - File uploader with validation
  - 3 analysis type buttons
  - Progress indicators
  - Tabbed results display
  - Download button
  - Professional styling

### requirements.txt
- **What it is**: List of Python packages to install
- **Main packages**:
  - `fastapi` - Web framework for backend
  - `uvicorn` - Server for FastAPI
  - `streamlit` - Web UI framework
  - `pdfplumber` - PDF text extraction
  - `openai` - OpenAI API client
  - `requests` - HTTP library

---

## 🐛 Troubleshooting

### "Cannot connect to backend"
**Problem**: Streamlit says it can't reach the FastAPI server

**Solution**:
1. Make sure Terminal 1 is running `python backend.py`
2. Check it says `Uvicorn running on http://127.0.0.1:8000`
3. Refresh Streamlit browser page (F5)

### "OPENAI_API_KEY not set"
**Problem**: Backend can't find API key

**Solution**:
1. Restart Terminal 1 after setting the environment variable
2. Or use a `.env` file instead (see Advanced Setup below)

### "ModuleNotFoundError: No module named X"
**Problem**: Missing Python packages

**Solution**:
```bash
pip install -r requirements.txt
```

### "Port 8000 already in use"
**Problem**: Another process using FastAPI port

**Solution**:
```bash
# Kill the process (Windows PowerShell):
Get-Process | Where-Object {$_.Port -eq 8000} | Stop-Process

# Or just use a different port in backend.py:
# Change: uvicorn.run(app, host="127.0.0.1", port=8001)
```

### "No text extracted from PDF"
**Problem**: PDF file doesn't have readable text

**Solution**:
- Use a text-based PDF (not scanned images)
- Try converting PDF to ensure it's not image-based
- Use a different document

### Analysis takes very long
**Problem**: Large document or slow API response

**Solution**:
- Try a shorter document (first 5-10 pages)
- Check OpenAI API status: https://status.openai.com
- Increase timeout in app.py if needed

---

## 📊 What Gets Analyzed

The application generates 7 sections of legal analysis:

1. **Case Summary** - Overview, facts, outcome
2. **Legal Brief (IRAC)** - Issues, Rules, Application, Conclusion
3. **Legal Arguments** - Both plaintiff and defendant perspectives
4. **Precedent Analysis** - Similar cases and their relevance
5. **Statutory Law** - Applicable laws and how they apply
6. **Strategy** - Strengths, weaknesses, recommendations
7. **Risk Assessment** - Low/Medium/High with reasoning

---

## ⚙️ Advanced Setup

### Using .env File

Instead of setting environment variables, create `.env`:

```bash
# File: .env
OPENAI_API_KEY=your-api-key-here
```

Then modify `backend.py`:
```python
from dotenv import load_dotenv
load_dotenv()
```

Install: `pip install python-dotenv`

### Using Different Models

Edit `backend.py` to use different models:

```python
# For GPT-3.5 (cheaper, faster)
model="gpt-3.5-turbo"

# For GPT-4 (slower, more accurate)
model="gpt-4"

# For GPT-4 Turbo (recommended)
model="gpt-4-turbo"
```

### Adjusting AI Behavior

Edit `backend.py` parameters:

```python
response = client.chat.completions.create(
    model="gpt-4-turbo",
    temperature=0.7,      # 0=deterministic, 1=creative
    max_tokens=3500       # Maximum response length
)
```

### Custom Analysis Types

Add new analysis types in `backend.py`:

```python
if analysis_type == "evidence":
    prompt += "\n\nFOCUS: Provide ONLY evidence analysis section."
```

---

## 🔒 Security Best Practices

1. **Never commit API keys** to git
2. **Use .env file** instead of environment variables
3. **Add .env to .gitignore**
4. **Rotate API keys** regularly
5. **Don't share terminals** with API keys visible

### .gitignore File

Create `.gitignore`:
```
.env
.env.local
__pycache__/
*.pyc
venv/
.DS_Store
```

---

## 📈 Performance Tips

1. **Smaller PDFs** - Faster analysis
2. **Text-based PDFs** - Better accuracy
3. **Simpler analysis types** - Quicker results
4. **Batch processing** - Analyze multiple documents

---

## 🚀 Deployment (Optional)

### Deploy Backend (Heroku)

1. Create `Procfile`:
   ```
   web: uvicorn backend:app --host 0.0.0.0 --port $PORT
   ```

2. Deploy:
   ```bash
   heroku login
   heroku create your-app-name
   git push heroku main
   ```

### Deploy Frontend (Streamlit Cloud)

1. Push to GitHub
2. Visit: https://share.streamlit.io
3. Connect your GitHub repo
4. Set `OPENAI_API_KEY` in secrets

---

## 📚 Learning Resources

- **FastAPI**: https://fastapi.tiangolo.com
- **Streamlit**: https://docs.streamlit.io
- **OpenAI API**: https://platform.openai.com/docs
- **PDF Processing**: https://github.com/jsvine/pdfplumber
- **IRAC Method**: https://en.wikipedia.org/wiki/IRAC

---

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] `requirements.txt` installed
- [ ] OpenAI API key obtained
- [ ] Environment variable set
- [ ] Backend starts without errors
- [ ] Frontend opens in browser
- [ ] Backend and frontend can communicate
- [ ] Test PDF uploads successfully
- [ ] Analysis completes fully
- [ ] Results display correctly
- [ ] Download button works

---

## 🆘 Support

**Still having issues?**

1. Check error messages in terminal
2. Verify all prerequisites
3. Review troubleshooting section above
4. Check OpenAI API status
5. Try with a different PDF
6. Restart both terminals

---

**You're all set! Upload a legal PDF and start analyzing.** ⚖️

