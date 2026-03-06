# Pawandeep Singh — Portfolio
### Built with FastAPI 🐍⚡

A modern, dark-themed AI/ML portfolio powered by **FastAPI** + **Jinja2** templates.

---

## 🚀 Quick Start

### 1. Clone / download this project

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the development server
```bash
uvicorn main:app --reload
```

### 4. Open your browser
```
http://localhost:8000
```

---

## 📁 Project Structure

```
portfolio/
├── main.py              ← FastAPI app + all data
├── requirements.txt     ← Python dependencies
├── templates/
│   └── index.html       ← Jinja2 HTML template
└── static/
    ├── css/
    │   └── style.css    ← All styles
    └── js/
        └── main.js      ← Animations & interactions
```

---

## ✏️ Customise

Open `main.py` and update:
- **`linkedin`** → your real LinkedIn URL
- **`github`** → your GitHub profile
- **`email`** → your email address
- **`PROJECTS`** → add your real projects
- **`SKILLS`** → update with your actual skills

---

## 🌐 Deploy

Deploy for free on **Railway**, **Render**, or **Fly.io**:

```bash
# Render / Railway — just push to GitHub and connect
# Start command:
uvicorn main:app --host 0.0.0.0 --port $PORT
```

---

## 🔌 Bonus API Endpoints

FastAPI auto-generates docs at:
```
http://localhost:8000/docs       ← Swagger UI
http://localhost:8000/redoc      ← ReDoc
http://localhost:8000/api/skills
http://localhost:8000/api/projects
http://localhost:8000/api/journey
```
