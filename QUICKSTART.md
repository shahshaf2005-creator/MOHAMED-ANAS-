# 🚀 QUICK START GUIDE

## ⚡ 5-Minute Setup

### Step 1: Set Up Your Environment

**Windows PowerShell:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope CurrentUser
.\setup.ps1
$env:OPENAI_API_KEY = "your-openai-api-key-here"
```

**Windows Command Prompt:**
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
set OPENAI_API_KEY=your-openai-api-key-here
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY="your-openai-api-key-here"
```

### Step 2: Start Backend (Terminal 1)
```bash
python backend.py
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Step 3: Start Frontend (Terminal 2)
```bash
streamlit run frontend.py
```

Browser opens to: `http://localhost:8501`

### Step 4: Use the App
1. Upload a legal PDF
2. Select analysis type
3. Click "Generate Analysis"
4. Review results
5. Download report

---

## 🎯 In VS Code

1. Open folder in VS Code
2. Open integrated terminal (Ctrl + `)
3. Split terminal:
   - **Terminal 1**: `python backend.py`
   - **Terminal 2**: `streamlit run frontend.py`
4. Open browser to shown URL
5. Upload case PDF and analyze

---

## 🔑 Getting Your API Key

1. Visit: https://platform.openai.com
2. Sign up or log in
3. Go to API keys section
4. Create new secret key
5. Copy and paste into setup

---

## ❌ Common Issues

| Issue | Solution |
|-------|----------|
| "Cannot connect to backend" | Make sure backend is running on terminal 1 |
| "OPENAI_API_KEY not set" | Restart terminals after setting key |
| "No text extracted from PDF" | PDF must have readable text (not image scans) |
| "ModuleNotFoundError" | Run `pip install -r requirements.txt` |
| "Port 8000 already in use" | Kill other process on port 8000 |

---

## 📊 What Gets Analyzed?

Your uploaded PDF is analyzed for:
- ✅ Case summary
- ✅ Legal issues (IRAC format)
- ✅ Legal arguments
- ✅ Precedent cases
- ✅ Applicable laws
- ✅ Strategy recommendations
- ✅ Legal citations
- ✅ Risk assessment

---

## ⚠️ Important

- **Not legal advice** - For research only
- **Consult attorneys** for real legal matters
- **API key is sensitive** - Never commit to git
- **PDFs only** - Supports PDF format only

---

**Ready to analyze legal cases? Start with Step 1 above!** ⚖️
