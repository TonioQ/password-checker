import hashlib # allows computing SHA-1 hashes locally
import requests # makes HTTPS call to HIBW

# Endpoint that supports prefix only query
HIBP_RANGE_URL = "https://api.pwnedpasswords.com/range/{}"

def sha1_hex(text: str) -> str: # Return hash of text as uppercase string
    return hashlib.sha1(text.encode("utf-8")).hexdigest().upper()

def pwned_count(password: str) -> int:
    digest = sha1_hex(password)

    prefix, suffix = digest[:5], digest[5:]

    resp = requests.get(HIBP_RANGE_URL.format(prefix), timeout=10)
    resp.raise_for_status()
    
    for line in resp.text.splitlines():
        try:
            found_suffix, count = line.split(":")
        except ValueError:
            continue

        if found_suffix.strip().upper() == suffix:
            return int(count.strip())
        
    return 0
