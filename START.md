# ⚖️ START HERE - 30 Second Quick Start

## The Absolute Fastest Way to Run

### 1️⃣ One-Time Setup (3 minutes)

```bash
pip install -r requirements.txt
```

### 2️⃣ Get Your API Key (2 minutes)

1. Go here: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy it

### 3️⃣ Set Your API Key

**PowerShell:**
```powershell
$env:OPENAI_API_KEY = "paste-your-key-here"
```

**Command Prompt:**
```cmd
set OPENAI_API_KEY=paste-your-key-here
```

**Mac/Linux:**
```bash
export OPENAI_API_KEY="paste-your-key-here"
```

### 4️⃣ Split Your Terminal

- Press `Ctrl + Shift + 5` (or click the split icon)
- Now you have 2 terminals side by side

### 5️⃣ Terminal 1: Start Backend

```bash
python backend.py
```

Wait for: `Uvicorn running on http://127.0.0.1:8000`

### 6️⃣ Terminal 2: Start Frontend

```bash
streamlit run app.py
```

Browser pops up automatically with the app.

### 7️⃣ Upload & Analyze

1. Pick a legal PDF
2. Click one of the 3 buttons
3. Wait for results
4. Read analysis or download report

**Done!** 🎉

---

## 🎯 What Each Button Does

| Button | What You Get |
|--------|-------------|
| 📄 **Full Analysis** | Case summary + legal brief + arguments + precedents + statutes + strategy + risk |
| 📝 **Summary Only** | Case summary + legal brief (fastest) |
| ⚔️ **Arguments & Strategy** | Plaintiff/defendant arguments + strategy recommendations |

---

## ❌ If Something Goes Wrong

| Problem | Fix |
|---------|-----|
| Red error: "Backend not running" | Make sure Terminal 1 is showing `Uvicorn running` message |
| Red error: "API key not set" | Set it again and restart Terminal 2 |
| Nothing happens | Refresh browser (F5) |
| Page doesn't load | Check Terminal 1 - any errors? |

---

## 📋 File Overview

- `backend.py` - Does all the AI analysis
- `app.py` - The web interface you see
- `requirements.txt` - Libraries that get installed
- `SETUP.md` - Detailed setup guide if you need help

---

## 🔑 Remember

- Your API key is private - never share it
- The backend must be running before you use the app
- Refresh browser if something looks wrong
- PDFs must be readable text (not scanned images)

---

**Questions?** Read `SETUP.md` for detailed explanations.

**Ready?** Start with step 1️⃣ above!

