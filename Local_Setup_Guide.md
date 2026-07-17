# Running the Fraud Detection Project Locally (VS Code)

This walks you through setting everything up from a blank Windows/Mac machine to actually
running the model and opening the dashboard in VS Code.

---

## 1. Install the tools

**Python (3.10 or newer)**
- Go to https://www.python.org/downloads/
- Download the installer for your OS
- **Windows: check the box "Add Python to PATH" during install** — this is the #1 thing people miss
- Verify it worked: open a terminal (Command Prompt / PowerShell / Mac Terminal) and run:
  ```
  python --version
  ```
  (On Mac it may be `python3 --version`)

**VS Code**
- Download from https://code.visualstudio.com/
- Install it, then open it

**VS Code Extensions** (open VS Code → click the Extensions icon on the left sidebar, or `Ctrl+Shift+X`):
- Search and install **"Python"** (by Microsoft) — gives you run/debug support
- Search and install **"SQLite Viewer"** (by Florian Klampfer) — lets you browse the `.db` file visually without extra software

**DB Browser for SQLite** (optional but nice — a GUI for running SQL queries)
- https://sqlitebrowser.org/dl/
- Download and install the version for your OS

---

## 2. Set up your project folder

1. Create a folder anywhere, e.g. `Documents/amex-fraud-project`
2. Open that folder in VS Code: `File → Open Folder...`
3. Drag in the files I gave you:
   - `exploration_queries.sql`
   - `train_model.py`
   - `dashboard.html`
   - `Fraud_Detection_Case_Study.docx`
   - `model_results.json`

---

## 3. Get the dataset

The actual Kaggle "Credit Card Fraud Detection" dataset (284,807 real transactions).

**Easiest way — direct download, no account needed:**
Open a terminal *inside VS Code* (`Terminal → New Terminal`) and run:
```bash
curl -o creditcard.csv https://raw.githubusercontent.com/nsethi31/Kaggle-Data-Credit-Card-Fraud-Detection/master/creditcard.csv
```
This file is ~98 MB, so it'll take a minute depending on your connection.

**Alternative — from Kaggle directly** (if you want the "official" source for your resume/README):
- Go to https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
- Make a free Kaggle account if you don't have one
- Click "Download" → unzip → you'll get `creditcard.csv`
- Move that file into your project folder

Either file is identical — same dataset.

---

## 4. Create a virtual environment (keeps packages isolated)

In the VS Code terminal, inside your project folder:

```bash
python -m venv venv
```

Activate it:
- **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
- **Windows (cmd):** `venv\Scripts\activate.bat`
- **Mac/Linux:** `source venv/bin/activate`

You'll know it worked because your terminal prompt will show `(venv)` at the start.

**In VS Code:** press `Ctrl+Shift+P` → type "Python: Select Interpreter" → choose the one that says `./venv/...`. This makes sure VS Code runs your code with the right environment.

---

## 5. Install the required packages

With the venv active:
```bash
pip install pandas numpy scikit-learn
```

That's everything `train_model.py` needs.

---

## 6. Run the SQL exploration

**Option A — DB Browser for SQLite (visual, recommended for beginners)**
1. Open DB Browser for SQLite
2. `File → Open Database` → but first you need the `.db` file created (see step 7 below, it gets created automatically when you run the Python script)
3. Once `fraud.db` exists, open it, go to the **Execute SQL** tab, paste in the contents of `exploration_queries.sql`, and run it query by query

**Option B — command line (if you install sqlite3)**
- Windows: download from https://www.sqlite.org/download.html (get the `sqlite-tools` zip, extract, add to PATH)
- Mac: already installed — just run `sqlite3` in Terminal
- Then: `sqlite3 fraud.db < exploration_queries.sql`

---

## 7. Run the model training script

In the VS Code terminal (with venv active, inside your project folder where `creditcard.csv` now lives):

```bash
python train_model.py
```

This will:
- Load the CSV and build `fraud.db` (the SQLite database)
- Clean duplicates
- Train Logistic Regression + Random Forest
- Print precision/recall/F1/ROC-AUC to the terminal
- Save `model_results.json` with all the numbers

Takes about 30-60 seconds on a normal laptop.

---

## 8. Open the dashboard

Just double-click `dashboard.html`, or right-click it in VS Code's file explorer → **"Reveal in File Explorer / Finder"** → double-click. It opens in your default browser — no server needed, it's a self-contained file.

*(If you want to edit the numbers in the dashboard after re-running the model with different parameters, open `dashboard.html` in VS Code and search for the hardcoded arrays near the bottom — like `hourRates`, `prPrecision` — and swap in your new values from `model_results.json`.)*

---

## 9. Open the case study doc

Just double-click `Fraud_Detection_Case_Study.docx` — opens in Word (or Google Docs/LibreOffice if you don't have Word).

---

## Quick troubleshooting

| Problem | Fix |
|---|---|
| `python` not recognized | Reinstall Python and check "Add to PATH", or use `python3` instead |
| `pip install` fails / permission error | Make sure your venv is activated (see step 4) — you should see `(venv)` in the terminal |
| VS Code runs the wrong Python | `Ctrl+Shift+P` → "Python: Select Interpreter" → pick the venv one |
| `creditcard.csv` not found error | Make sure it's in the same folder as `train_model.py`, and you're running the script from that folder |
| curl not recognized (old Windows) | Just use the Kaggle download method instead (step 3, alternative) |

---

## Optional: put it on GitHub

Once it's running locally, this is worth pushing to GitHub as a portfolio piece — happy to write you a clean README for that when you're ready.
