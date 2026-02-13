# Beginner RAG

A simple RAG app: load a PDF, search it, and get AI answers from it. Built for beginners.

---

## How to run this app (step by step)

### Step 1: Open a terminal in this folder

- In VS Code: open the `beginner-rag` folder, then open the terminal (e.g. **Terminal → New Terminal**).
- Or: open PowerShell or Command Prompt and go to this folder:
  ```powershell
  cd path\to\beginner-rag
  ```

### Step 2: Create a virtual environment

Run:

```powershell
python -m venv .venv
```

This creates a `.venv` folder so dependencies stay separate from the rest of your system.

### Step 3: Activate the virtual environment

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**Mac / Linux:**
```bash
source .venv/bin/activate
```

You should see `(.venv)` at the start of your command line.

### Step 4: Install dependencies

```powershell
pip install -r requirements.txt
```

Wait until all packages are installed.

### Step 5: Add your OpenAI API key

1. Create a file named `.env` in this folder (same folder as `app.py`).
2. Add this line and replace the value with your real key:
   ```
   OPENAI_API_KEY=sk-your-actual-openai-key-here
   ```
3. Save the file.  
   (Get a key from [OpenAI API keys](https://platform.openai.com/api-keys) if you don’t have one.)

### Step 6: Add a PDF

Put a PDF in this folder and name it either:

- `attention.pdf`, or  
- `sample.pdf`

The app will look for these names. You can use any PDF you want (e.g. the "Attention Is All You Need" paper).

### Step 7: Run the app

```powershell
python app.py
```

The app will load the PDF, build a search index, ask the model "What are the key takeaways from the document in 5 lines?" and print the answer.

---

## Summary

| Step | What to do |
|------|------------|
| 1 | Open terminal in this folder |
| 2 | `python -m venv .venv` |
| 3 | Activate `.venv` (see commands above) |
| 4 | `pip install -r requirements.txt` |
| 5 | Create `.env` with `OPENAI_API_KEY=sk-...` |
| 6 | Add `attention.pdf` or `sample.pdf` |
| 7 | `python app.py` |

---

## Requirements

- Python 3.11 or newer (3.12 or 3.14 recommended)
- An OpenAI API key
