# 🧩 Project Setup Guide

This project uses **[uv](https://github.com/astral-sh/uv)** for managing the Python environment and dependencies — it's a fast drop-in replacement for `pip` and `venv`.

---

## 🚀 Quick Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd <your-project-folder>
```

### 2. Create (or recreate) the virtual environment

```bash
uv venv
```

### 3. Activate the environment:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 4. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 5. Run the project

```bash
python main.py
```