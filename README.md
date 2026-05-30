# 🚀 AI CV Analyzer

An AI-powered CV analysis tool that gives you instant, structured feedback on your CV — including a score, skill analysis, missing skills, job role suggestions, and a job description matcher.

Built with **Python**, **Streamlit**, and **Google Gemini AI**.

---

## ✨ Features

- 📊 **CV Score (0-100)** — instant AI scoring with justification
- ✅ **Strong Skills Detection** — highlights your best skills
- ⚠️ **Missing Skills Detection** — tells you what to add
- 💼 **Job Role Suggestions** — 3-5 roles you're suited for
- 📈 **Improvement Tips** — actionable advice to strengthen your CV
- 🎯 **Job Description Matcher** — paste any job posting and get a match % score

---

## 🖥️ Demo

> 🔗 Live demo coming soon

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web UI |
| Google Gemini 2.5 Flash | AI analysis |
| PyPDF2 | PDF text extraction |
| python-dotenv | Environment variable management |

---

## ⚡ Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/TuranBabali/ai-cv-analyzer.git
cd ai-cv-analyzer
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the root directory:
```
GEMINI_API_KEY=your_gemini_api_key_here
```
Get your free Gemini API key at 👉 https://aistudio.google.com

### 5. Run the app
```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
ai-cv-analyzer/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env                # API keys (never commit this!)
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

---

## 🗺️ Roadmap

- [ ] Deploy live demo on Streamlit Cloud
- [ ] Rebuild as full Django web app with user authentication
- [ ] CV history and analysis tracking per user
- [ ] Export analysis report as PDF
- [ ] Support for DOCX files

---

## 📄 License

MIT License — feel free to use and build on this project.

---

<p align="center">Built by <a href="https://github.com/TuranBabali">Turan Babali</a></p>
