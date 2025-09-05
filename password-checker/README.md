# Password Strength & Breach Checker 🔐

A small Python CLI that scores password strength and checks if a password appears in known breaches using Have I Been Pwned’s k-anonymity API.  
Built to practice practical security, clean packaging, and testing.

---

## Features
- Rates a password on a 0–10 scale (length, variety of characters).
- Flags weak patterns (like `qwerty`, common words, or repeats).
- Suggests improvements for stronger passwords.
- Checks if the password appears in known breaches (privacy-safe via k-anonymity).
- Clean CLI output that’s easy to read.

---

## Setup

Clone the repo and move into it:
```bash
git clone https://github.com/<your-username>/password-checker.git
cd password-checker
```

Create a virtual environment and activate it:
```bash
python3 -m venv .venv
source .venv/bin/activate   # mac/linux
# .venv\Scripts\activate    # windows
```

Install the requirements:
```bash
python3 -m pip install -r requirements.txt
```

---

## Run

From the project root:
```bash
python3 -m pwcheck.cli
```

You’ll be prompted to enter a password (input is hidden for safety).  
Example output:

```
🔑 Strength Score: 2/10
   Length: 8  Classes: 1
   Tips:
    - Use at least 12+ characters.
    - Mix upper, lower, numbers, and symbols.
    - Avoid common words/phrases (e.g., 'password').

⚠️ Breach Status: Found 3,730,471 times in known breaches.
```

---

## Test

Run the unit tests with:
```bash
pytest -q
```

Example result:
```
..
2 passed in 0.05s
```

---

## Why

I wanted a project that’s practical, shows off Python basics, and ties into IT/Security work.  
It’s not a full password manager, just a clean demo of good password hygiene and safe API use.
