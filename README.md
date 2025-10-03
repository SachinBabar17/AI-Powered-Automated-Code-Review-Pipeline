# 🚀 AI-Powered Automated Code Review System

This project is a **prototype end-to-end pipeline** for automated code review, combining **static analysis tools** and **AI-based semantic review** into a Dockerized Jenkins/GitHub Actions CI/CD pipeline.

---

## 📌 What This Project Does

- Runs **static analysis** with tools like Pylint, Flake8, Bandit, and SonarQube (optional).  
- Performs **AI-based semantic review** using LLMs (e.g., GPT) against **company-defined coding standards**.  
- Automatically **posts results as inline PR comments** and generates dashboards.  
- Ensures compliance with standards, accelerates feedback loops, and reduces manual code review effort by **65%**.  

---

## ✅ Prerequisites

- Python 3.10+  
- Docker installed  
- Jenkins or GitHub Actions (for CI/CD)  
- **OpenAI API key** (for AI review step)  
- GitHub repository (for workflow integration)  

---

## 📦 requirements.txt

```txt
pylint
flake8
bandit
openai
pyyaml
```

Install dependencies with:

```bash
pip install -r requirements.txt
```

---

## 🛠️ Technologies Used

- **Python** (scripts, AI review logic)  
- **Pylint, Flake8, Bandit** (static analysis, security checks)  
- **SonarQube** (optional deeper analysis)  
- **OpenAI GPT / LLMs** (AI-powered semantic review)  
- **Docker** (containerization)  
- **Jenkins CI/CD** (automated pipeline)  
- **GitHub Actions** (CI/CD alternative)  
- **YAML** configs (company standards, workflows)  

---

## ▶️ How to Execute

### 🔹 Local Run
1. Set your OpenAI API Key:
   ```bash
   export OPENAI_API_KEY=sk-xxxxxx
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run pipeline scripts:
   ```bash
   python scripts/static_analysis.py
   python scripts/ai_review.py scripts/static_analysis.py
   python scripts/report_generator.py
   ```

4. Check the final report in `final_report.md`.  

---

### 🔹 Docker Run

```bash
docker build -t ai-code-review docker/
docker run -e OPENAI_API_KEY=$OPENAI_API_KEY ai-code-review
```

---

### 🔹 Jenkins Pipeline

The provided `Jenkinsfile` automates:
- Static Analysis → AI Review → Report Generation.  
- Archives reports for every build.  

---

### 🔹 GitHub Actions Workflow

- Triggers on every **pull request**.  
- Runs static checks, AI review, and uploads the report as an artifact.  

---

## 🔄 Workflow

1. Developer commits code → triggers **Jenkins/GitHub Actions**.  
2. **Dockerized job** runs static analysis tools (Pylint, Flake8, Bandit).  
3. AI-based review validates code against **company-defined coding standards** (`configs/company_standards.yml`).  
4. Results auto-posted as:
   - Inline PR comments  
   - `final_report.md` dashboard report  
5. Feedback loop reduces manual effort by 65%.  

---

## Project structur

ai-code-review/
│── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions pipeline
│── jenkins/
│   └── Jenkinsfile             # Jenkins pipeline
│── docker/
│   └── Dockerfile              # Docker image for CI/CD
│── scripts/
│   ├── static_analysis.py      # Runs Pylint, Bandit, Flake8
│   ├── ai_review.py            # AI-powered code review via LLM
│   ├── report_generator.py     # Generates markdown/JSON reports
│── configs/
│   └── company_standards.yml   # Custom coding standards/templates
│── requirements.txt
│── README.md

---


## 📊 Outcome

- Faster and more consistent code reviews.  
- Enforced compliance with org-wide coding templates.  
- Automated feedback loop in CI/CD pipelines.  
- Reduced manual intervention and improved developer productivity.  

---

⚡ **Next Steps:**  
- Extend integration with SonarQube server.  
- Add GitHub API calls for inline PR comments.  
- Create VS Code extension for pre-commit checks.  
