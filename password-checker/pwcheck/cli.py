import sys
import getpass
from pwcheck.strength import score_password      # bring in strength checker
from pwcheck.breach import pwned_count           # bring in breach checker

def main():
    # Step 1: Get the password
    if sys.stdin.isatty():
        pw = getpass.getpass("Enter password to check: ")
    else:
        pw = sys.stdin.read().strip()

    # Step 2: Strength analysis
    s = score_password(pw)
    print(f"\n🔑 Strength Score: {s['score']}/10")
    print(f"   Length: {s['length']}  Classes: {s['classes']}")

    if s["tips"]:
        print("   Tips:")
        for t in s["tips"]:
            print(f"    - {t}")

    # Step 3: Breach lookup
    try:
        count = pwned_count(pw)
        if count > 0:
            print(f"\n⚠️ Breach Status: Found {count:,} times in known breaches.")
        else:
            print("\n✅ Breach Status: Not found in known breaches.")
    except Exception:
        print("\n❌ Breach check skipped (network error).")

if __name__ == "__main__":
    main()
