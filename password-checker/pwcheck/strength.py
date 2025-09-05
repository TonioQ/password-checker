import re  # Regular expressions for pattern checks

# Common weak words
COMMON_PATTERNS = [
    r"(?:password|letmein|qwerty|123456|admin|welcome)",
    r"(?:summer|winter|spring|fall|dragon|iloveyou)",
]

# Easy sequences users use
KEYBOARD_SEQUENCES = ["qwerty", "asdf", "zxcv", "1234", "abcd"]

def score_password(pw: str) -> dict:
    """
    Strength check:
    - length + character variety
    - penalties for common words, keyboard sequences, repeated chars
    - 0-10 score + actionable tips
    """
    length = len(pw)

    # Character-class presence (booleans)
    lowers  = bool(re.search(r"[a-z]", pw))         # has lowercase?
    uppers  = bool(re.search(r"[A-Z]", pw))         # has uppercase?
    digits  = bool(re.search(r"\d", pw))            # has a digit?
    symbols = bool(re.search(r"[^\w\s]", pw))       # has a symbol? (non-alnum)

    classes = sum([lowers, uppers, digits, symbols])  # how many classes (0–4)

    # Pattern penalties
    pw_lower = pw.lower()
    common   = any(re.search(p, pw_lower) for p in COMMON_PATTERNS)  # contains weak word?
    keyboard = any(seq in pw_lower for seq in KEYBOARD_SEQUENCES)    # contains easy sequence?
    repeats  = bool(re.search(r"(.)\1{2,}", pw))                      # same char 3+ times?

    # Scoring 
    score = 0
    score += min(6, length // 3)   # reward length up to 6 pts (1 per 3 chars)
    score += classes * 2           # reward diversity (max 8 if all 4 classes)

    # Penalties (subtract for weak patterns)
    if common:   score -= 4
    if keyboard: score -= 2
    if repeats:  score -= 2

    # Clamp to 0..10
    score = max(0, min(score, 10))

    # Tips based on what’s missing
    tips = []
    if length < 12:
        tips.append("Use at least 12+ characters.")
    if classes < 3:
        tips.append("Mix upper, lower, numbers, and symbols.")
    if common:
        tips.append("Avoid common words/phrases (e.g., 'password', seasons).")
    if keyboard:
        tips.append("Avoid easy patterns like 'qwerty' or '1234'.")
    if repeats:
        tips.append("Avoid repeating the same character 3+ times in a row.")

    return {
        "length": length,
        "classes": classes,
        "penalties": {"common": common, "keyboard": keyboard, "repeats": repeats},
        "score": score,
        "tips": tips,
    }

def suggest_stronger(pw: str) -> str:
    """
    Suggest a stronger variant:
    - ensure missing classes (upper, digit, symbol)
    - pad to a minimum length of 12
    Deterministic and simple (no randomness).
    """
    import re

    base = pw

    # Ensure character classes
    if not re.search(r"[A-Z]", base):
        base += "A"
    if not re.search(r"\d", base):
        base += "7"
    if not re.search(r"[^\w\s]", base):
        base += "!"

    # Pad to minimum length 12 using a fixed chunk
    chunk = "Aa1!"
    while len(base) < 12:
        need = 12 - len(base)
        base += chunk[:need]

    return base

