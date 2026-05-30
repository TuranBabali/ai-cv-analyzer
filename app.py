import streamlit as st
import os
import re
import json
from PyPDF2 import PdfReader
import google.generativeai as genai
from dotenv import load_dotenv

# -------------------
# CONFIG
# -------------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="AI CV Analyzer",
    page_icon="🚀",
    layout="wide"
)

# -------------------
# DARK THEME CSS
# -------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    background-color: #0a0a0f;
    color: #e2e8f0;
}
.stApp { background: #0a0a0f; }
#MainMenu, footer, header {visibility: hidden;}
.block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 1100px; }

.hero {
    text-align: center;
    padding: 3rem 2rem 2rem;
    background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #0f0f1a 100%);
    border-radius: 20px;
    border: 1px solid #1e1e3a;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle at 50% 50%, rgba(99, 102, 241, 0.08) 0%, transparent 60%);
    pointer-events: none;
}
.hero h1 {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(135deg, #818cf8, #c084fc, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
}
.hero p { color: #94a3b8; font-size: 1.1rem; margin-bottom: 2rem; }
.feature-pills { display: flex; flex-wrap: wrap; gap: 0.5rem; justify-content: center; margin-top: 1rem; }
.pill {
    background: rgba(99, 102, 241, 0.15);
    border: 1px solid rgba(99, 102, 241, 0.3);
    color: #a5b4fc;
    padding: 0.3rem 0.9rem;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 500;
}

.upload-section {
    background: #111118;
    border: 1px solid #1e1e3a;
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}
.section-title {
    font-size: 1.2rem;
    font-weight: 600;
    color: #e2e8f0;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.score-container {
    text-align: center;
    padding: 2rem;
    background: linear-gradient(135deg, #111118, #1a1a2e);
    border-radius: 16px;
    border: 1px solid #1e1e3a;
    margin-bottom: 1.5rem;
}
.score-circle {
    width: 140px;
    height: 140px;
    border-radius: 50%;
    margin: 0 auto 1rem;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2.5rem;
    font-weight: 700;
}
.score-label {
    color: #94a3b8;
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

.report-card {
    background: #111118;
    border: 1px solid #1e1e3a;
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.2rem;
}
.report-card:hover { border-color: #3730a3; }
.card-header {
    font-size: 1rem;
    font-weight: 600;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.card-header.green { color: #34d399; }
.card-header.red { color: #f87171; }
.card-header.blue { color: #60a5fa; }
.card-header.yellow { color: #fbbf24; }

.tag-container { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.tag {
    padding: 0.3rem 0.8rem;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 500;
    font-family: 'JetBrains Mono', monospace;
}
.tag.green { background: rgba(52, 211, 153, 0.1); border: 1px solid rgba(52, 211, 153, 0.3); color: #34d399; }
.tag.red { background: rgba(248, 113, 113, 0.1); border: 1px solid rgba(248, 113, 113, 0.3); color: #f87171; }
.tag.blue { background: rgba(96, 165, 250, 0.1); border: 1px solid rgba(96, 165, 250, 0.3); color: #60a5fa; }

.job-role {
    background: rgba(99, 102, 241, 0.08);
    border: 1px solid rgba(99, 102, 241, 0.2);
    border-radius: 10px;
    padding: 0.6rem 1rem;
    margin-bottom: 0.5rem;
    color: #a5b4fc;
    font-weight: 500;
}

.tip {
    background: rgba(251, 191, 36, 0.06);
    border-left: 3px solid #fbbf24;
    border-radius: 0 8px 8px 0;
    padding: 0.7rem 1rem;
    margin-bottom: 0.6rem;
    color: #e2e8f0;
    font-size: 0.92rem;
    line-height: 1.5;
}

.match-container {
    background: linear-gradient(135deg, #111118, #1a1a2e);
    border-radius: 16px;
    border: 1px solid #1e1e3a;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}
.match-bar-bg {
    background: #1e1e3a;
    border-radius: 999px;
    height: 12px;
    margin: 0.5rem 0 1.5rem;
    overflow: hidden;
}
.match-bar-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #6366f1, #c084fc);
}

.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 2rem !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    width: 100%;
}
.stButton > button:hover { opacity: 0.85 !important; }

[data-testid="stFileUploader"] {
    background: #0f0f1a;
    border: 2px dashed #1e1e3a;
    border-radius: 12px;
    padding: 1rem;
}

.stTextArea textarea {
    background: #0f0f1a !important;
    border: 1px solid #1e1e3a !important;
    color: #94a3b8 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
    border-radius: 10px !important;
}

[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: #111118;
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background: transparent;
    color: #64748b;
    border-radius: 8px;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 500;
}
[data-testid="stTabs"] [aria-selected="true"] {
    background: #1e1e3a !important;
    color: #a5b4fc !important;
}

hr { border-color: #1e1e3a; }
</style>
""", unsafe_allow_html=True)

# -------------------
# HERO
# -------------------
st.markdown("""
<div class="hero">
    <h1>🚀 AI CV Analyzer</h1>
    <p>Transform your CV into a professional career report — powered by Gemini AI</p>
    <div class="feature-pills">
        <span class="pill">📊 CV Score</span>
        <span class="pill">💡 Skill Analysis</span>
        <span class="pill">🔍 Missing Skills</span>
        <span class="pill">🎯 Job Matcher</span>
        <span class="pill">📈 Career Tips</span>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------
# FUNCTIONS
# -------------------
def extract_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text.strip()


def analyze_cv(cv_text):
    prompt = f"""
You are a senior HR recruiter and career coach.

Analyze this CV and return ONLY a JSON object with exactly these keys:
{{
  "score": <integer 0-100>,
  "score_justification": "<one sentence>",
  "strong_skills": ["skill1", "skill2", ...],
  "missing_skills": ["skill1", "skill2", ...],
  "job_roles": ["role1", "role2", "role3"],
  "improvement_tips": ["tip1", "tip2", "tip3", "tip4", "tip5"]
}}

Return ONLY the JSON. No markdown, no extra text.

CV:
{cv_text}
"""
    try:
        response = model.generate_content(prompt)
        if not response.candidates:
            return None, "⚠️ No response generated."
        candidate = response.candidates[0]
        if candidate.finish_reason not in (1,):
            return None, f"⚠️ Response blocked (reason code: {candidate.finish_reason})"
        if not candidate.content or not candidate.content.parts:
            return None, "⚠️ Empty response from AI."
        raw = re.sub(r"```json|```", "", response.text.strip()).strip()
        return json.loads(raw), None
    except Exception as e:
        return None, f"❌ Error: {str(e)}"


def match_cv_to_job(cv_text, job_description):
    prompt = f"""
You are a senior HR recruiter.

Compare this CV to the job description and return ONLY a JSON object:
{{
  "match_score": <integer 0-100>,
  "matched_skills": ["skill1", "skill2", ...],
  "missing_skills": ["skill1", "skill2", ...],
  "verdict": "<2-3 sentence summary of fit>",
  "tips": ["tip1", "tip2", "tip3"]
}}

Return ONLY the JSON. No markdown, no extra text.

CV:
{cv_text}

Job Description:
{job_description}
"""
    try:
        response = model.generate_content(prompt)
        if not response.candidates:
            return None, "⚠️ No response generated."
        candidate = response.candidates[0]
        if candidate.finish_reason not in (1,):
            return None, f"⚠️ Response blocked (reason code: {candidate.finish_reason})"
        if not candidate.content or not candidate.content.parts:
            return None, "⚠️ Empty response from AI."
        raw = re.sub(r"```json|```", "", response.text.strip()).strip()
        return json.loads(raw), None
    except Exception as e:
        return None, f"❌ Error: {str(e)}"


def score_color(score):
    if score >= 80: return "#34d399", "#052e16"
    if score >= 60: return "#60a5fa", "#0c1a2e"
    if score >= 40: return "#fbbf24", "#1c1300"
    return "#f87171", "#1c0a0a"

def match_color(score):
    if score >= 75: return "#34d399"
    if score >= 50: return "#fbbf24"
    return "#f87171"

# -------------------
# MAIN UI
# -------------------
st.markdown('<div class="section-title">📄 Upload your CV</div>', unsafe_allow_html=True)
uploaded_file = st.file_uploader("Drop your PDF CV here", type="pdf", label_visibility="collapsed")

if uploaded_file:
    cv_text = extract_text(uploaded_file)

    if not cv_text:
        st.error("⚠️ Could not extract text. Make sure it's not a scanned/image-only PDF.")
    else:
        with st.expander("📋 View extracted CV text", expanded=False):
            st.text_area("", cv_text, height=200, label_visibility="collapsed")

        st.markdown("---")
        tab1, tab2 = st.tabs(["📊 CV Analysis", "🎯 Job Matcher"])

        # ---- TAB 1: CV Analysis ----
        with tab1:
            if st.button("🚀 Analyze My CV", key="analyze_btn"):
                with st.spinner("AI is analyzing your CV..."):
                    data, error = analyze_cv(cv_text)

                if error:
                    st.error(error)
                elif data:
                    score = data.get("score", 0)
                    color, bg = score_color(score)

                    st.markdown(f"""
                    <div class="score-container">
                        <div class="score-circle" style="background: {bg}; border: 4px solid {color}; color: {color};">
                            {score}
                        </div>
                        <div class="score-label">CV Score</div>
                        <p style="color: #94a3b8; margin-top: 0.5rem; font-size: 0.9rem;">{data.get("score_justification", "")}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    col1, col2 = st.columns(2)

                    with col1:
                        skills_html = "".join([f'<span class="tag green">{s}</span>' for s in data.get("strong_skills", [])])
                        st.markdown(f"""
                        <div class="report-card">
                            <div class="card-header green">✅ Strong Skills</div>
                            <div class="tag-container">{skills_html}</div>
                        </div>
                        """, unsafe_allow_html=True)

                        roles_html = "".join([f'<div class="job-role">💼 {r}</div>' for r in data.get("job_roles", [])])
                        st.markdown(f"""
                        <div class="report-card">
                            <div class="card-header blue">💼 Suggested Job Roles</div>
                            {roles_html}
                        </div>
                        """, unsafe_allow_html=True)

                    with col2:
                        missing_html = "".join([f'<span class="tag red">{s}</span>' for s in data.get("missing_skills", [])])
                        st.markdown(f"""
                        <div class="report-card">
                            <div class="card-header red">⚠️ Missing Skills</div>
                            <div class="tag-container">{missing_html}</div>
                        </div>
                        """, unsafe_allow_html=True)

                        tips_html = "".join([f'<div class="tip">💡 {t}</div>' for t in data.get("improvement_tips", [])])
                        st.markdown(f"""
                        <div class="report-card">
                            <div class="card-header yellow">📈 Improvement Tips</div>
                            {tips_html}
                        </div>
                        """, unsafe_allow_html=True)

        # ---- TAB 2: Job Matcher ----
        with tab2:
            st.markdown('<div class="section-title">🎯 Paste a Job Description</div>', unsafe_allow_html=True)
            job_desc = st.text_area(
                "",
                placeholder="Paste the job description here...",
                height=200,
                label_visibility="collapsed",
                key="job_desc"
            )

            if st.button("🎯 Match CV to Job", key="match_btn"):
                if not job_desc.strip():
                    st.warning("Please paste a job description first.")
                else:
                    with st.spinner("Matching your CV to the job..."):
                        data, error = match_cv_to_job(cv_text, job_desc)

                    if error:
                        st.error(error)
                    elif data:
                        match = data.get("match_score", 0)
                        bar_color = match_color(match)

                        st.markdown(f"""
                        <div class="match-container">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <span style="font-weight: 600; font-size: 1rem; color: #e2e8f0;">Match Score</span>
                                <span style="font-size: 1.8rem; font-weight: 700; color: {bar_color};">{match}%</span>
                            </div>
                            <div class="match-bar-bg">
                                <div class="match-bar-fill" style="width: {match}%;"></div>
                            </div>
                            <p style="color: #94a3b8; font-size: 0.92rem; line-height: 1.6;">{data.get("verdict", "")}</p>
                        </div>
                        """, unsafe_allow_html=True)

                        col1, col2 = st.columns(2)

                        with col1:
                            matched_html = "".join([f'<span class="tag green">{s}</span>' for s in data.get("matched_skills", [])])
                            st.markdown(f"""
                            <div class="report-card">
                                <div class="card-header green">✅ Matched Skills</div>
                                <div class="tag-container">{matched_html}</div>
                            </div>
                            """, unsafe_allow_html=True)

                        with col2:
                            missing_html = "".join([f'<span class="tag red">{s}</span>' for s in data.get("missing_skills", [])])
                            st.markdown(f"""
                            <div class="report-card">
                                <div class="card-header red">❌ Missing Skills</div>
                                <div class="tag-container">{missing_html}</div>
                            </div>
                            """, unsafe_allow_html=True)

                        tips_html = "".join([f'<div class="tip">💡 {t}</div>' for t in data.get("tips", [])])
                        st.markdown(f"""
                        <div class="report-card">
                            <div class="card-header yellow">📝 How to Improve Your Match</div>
                            {tips_html}
                        </div>
                        """, unsafe_allow_html=True)

else:
    st.markdown("""
    <div style="text-align: center; padding: 3rem; color: #334155;">
        <div style="font-size: 3rem;">📂</div>
        <div style="font-size: 1rem; margin-top: 0.5rem;">Upload your CV above to get started</div>
    </div>
    """, unsafe_allow_html=True)