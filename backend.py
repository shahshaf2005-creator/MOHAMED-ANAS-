"""
AI Legal Research and Writing Assistant - Backend (FastAPI)
Intelligent legal case analysis with IRAC methodology
"""

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber
from openai import OpenAI, OpenAIError
import os

# Optional local free AI fallback
LOCAL_AI_PIPELINE = None
LOCAL_AI_MODEL = "google/flan-t5-small"


def get_local_ai_pipeline():
    global LOCAL_AI_PIPELINE
    if LOCAL_AI_PIPELINE is None:
        try:
            from transformers import pipeline
        except ImportError as e:
            raise ValueError(
                "Local AI fallback is unavailable. Install required packages: pip install transformers torch sentencepiece"
            ) from e
        LOCAL_AI_PIPELINE = pipeline(
            "text-generation",
            model=LOCAL_AI_MODEL,
            device=-1,
            truncation=True,
        )
    return LOCAL_AI_PIPELINE


def generate_local_analysis(prompt: str) -> str:
    pipeline = get_local_ai_pipeline()
    result = pipeline(
        prompt,
        max_new_tokens=512,
        do_sample=False,
        num_beams=2,
    )
    return result[0]["generated_text"]


# Initialize FastAPI app
app = FastAPI(title="Legal AI Assistant", version="1.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client lazily
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


# ============================================
# HELPER FUNCTIONS
# ============================================

def extract_pdf_text(file) -> str:
    """Extract text from PDF file"""
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()


def create_master_prompt(case_text: str) -> str:
    """Create comprehensive legal analysis prompt using IRAC method"""
    
    prompt = f"""You are a senior legal expert with decades of experience in legal analysis, case law, and statutory interpretation.

Your task is to analyze the following legal case document with precision, structure, and clarity. Follow the IRAC method (Issues, Rules, Application, Conclusion) and provide comprehensive legal analysis.

=====================================================
ANALYSIS SECTIONS (FOLLOW THIS STRUCTURE EXACTLY)
=====================================================

1. CASE SUMMARY
   - Brief background of the case
   - Key facts presented (in chronological order)
   - Final judgment or outcome
   
2. LEGAL BRIEF (IRAC FORMAT)
   
   Facts:
   - Summarize the relevant facts of the case
   
   Issues:
   - What are the key legal questions presented?
   - What is the central dispute?
   
   Rules:
   - What laws, statutes, or legal principles apply?
   - Include specific sections or acts if mentioned
   
   Application:
   - How do the rules apply to these specific facts?
   - Connect the law to the case logically
   
   Conclusion:
   - What is the legal outcome?
   - What does the court decide?

3. LEGAL ARGUMENTS
   
   Plaintiff/Petitioner Arguments:
   - What is their position?
   - What legal reasoning supports them?
   - What facts support their case?
   
   Defendant/Respondent Arguments:
   - What is their position?
   - What legal reasoning supports them?
   - What counter-arguments do they make?

4. PRECEDENT ANALYSIS
   - Are there similar cases mentioned?
   - How do they relate to this case?
   - Are they binding or persuasive precedents?
   - If no precedents mentioned: "Not explicitly mentioned in the document"

5. STATUTORY LAW ANALYSIS
   - Which laws or statutes apply?
   - How specifically do they apply to this case?
   - Are there jurisdictional considerations?
   - If no statutes mentioned: "Not explicitly mentioned in the document"

6. STRATEGIC RECOMMENDATIONS
   - What are the case's strongest arguments?
   - What are the case's weaknesses or risks?
   - What is the recommended legal strategy?
   - What should be the next steps?

7. RISK ASSESSMENT
   Risk Level: [Low / Medium / High]
   
   Reasoning:
   - Why is this case classified at this risk level?
   - What factors influence the risk?
   - How could the risk be mitigated?

=====================================================
CRITICAL INSTRUCTIONS
=====================================================

✓ Use IRAC method for all legal analysis
✓ Structure output with clear headings
✓ Maintain professional legal tone
✓ Do NOT hallucinate laws, cases, or statutes
✓ Be conservative in your interpretations
✓ If information is missing: state "Not explicitly mentioned in the document"
✓ Cite specific laws/cases if they are mentioned
✓ Provide reasoning for all conclusions
✓ Focus on what can be inferred from the document

=====================================================
CASE DOCUMENT TO ANALYZE
=====================================================

{case_text}

=====================================================
BEGIN ANALYSIS
=====================================================
"""
    return prompt


def analyze_case(case_text: str, analysis_type: str = "full") -> str:
    """
    Analyze case using OpenAI GPT-3.5-turbo
    
    Args:
        case_text: Extracted case document text
        analysis_type: "full", "summary", or "arguments"
    
    Returns:
        Structured legal analysis
    """
    prompt = create_master_prompt(case_text)
    
    # Adjust prompt based on analysis type
    if analysis_type == "summary":
        prompt += "\n\nFOCUS: Provide ONLY sections 1 and 2 (Case Summary and Legal Brief)."
    elif analysis_type == "arguments":
        prompt += "\n\nFOCUS: Provide ONLY sections 3 and 6 (Legal Arguments and Strategic Recommendations)."

    if client is None:
        return generate_local_analysis(prompt)

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert legal analyst. Provide thorough, accurate analysis. Never hallucinate laws or cases. Use IRAC method."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=3500
        )
    except OpenAIError as e:
        error_code = getattr(e, "code", "").lower() if hasattr(e, "code") else ""
        status_code = getattr(e, "status_code", None)
        error_message = str(e)

        if status_code == 429 or "insufficient_quota" in error_code or "quota" in error_message.lower():
            if LOCAL_AI_PIPELINE is not None or "transformers" in str(e).lower():
                return generate_local_analysis(prompt)
            return generate_local_analysis(prompt)
        elif status_code == 401 or "invalid_api_key" in error_code or "authentication" in error_message.lower():
            return generate_local_analysis(prompt)
        elif status_code == 429 or "rate_limit" in error_code or "rate_limit" in error_message.lower():
            return generate_local_analysis(prompt)
        elif "model_not_found" in error_code or "model" in error_message.lower():
            return generate_local_analysis(prompt)
        else:
            raise ValueError(f"OpenAI API error: {error_message}")
    except ValueError:
        raise
    except Exception as e:
        raise ValueError(f"AI analysis failed: {str(e)}")

    return response.choices[0].message.content


# ============================================
# API ENDPOINTS
# ============================================

@app.get("/")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "running",
        "message": "AI Legal Research Assistant Backend",
        "version": "1.0"
    }


@app.post("/analyze")
async def analyze_case_endpoint(
    file: UploadFile = File(...),
    analysis_type: str = "full"
):
    """
    Main analysis endpoint
    
    Args:
        file: Uploaded PDF file
        analysis_type: "full", "summary", or "arguments"
    
    Returns:
        JSON with analysis results
    """
    try:
        # Validate file type
        if not file.filename.lower().endswith('.pdf'):
            return {
                "status": "error",
                "message": "Only PDF files are supported"
            }
        
        # Extract text from PDF
        case_text = extract_pdf_text(file.file)
        
        # Validate extracted text
        if len(case_text) < 100:
            return {
                "status": "error",
                "message": "PDF contains too little text. Please try another document."
            }
        
        # Generate legal analysis
        analysis = analyze_case(case_text, analysis_type)
        
        return {
            "status": "success",
            "analysis": analysis,
            "doc_length": len(case_text),
            "analysis_type": analysis_type
        }
    
    except ValueError as e:
        return {
            "status": "error",
            "message": str(e)
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Analysis failed: {str(e)}"
        }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
