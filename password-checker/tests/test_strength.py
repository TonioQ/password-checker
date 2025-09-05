from pwcheck.strength import score_password, suggest_stronger

def test_score_password():
    # weak pw should have lower score than strong pw
    weak = score_password("password")
    strong = score_password("Th1sIsStr0nger123!")

    assert weak["score"] < strong["score"]

def test_suggest_stronger():
    suggestion = suggest_stronger("short")
    assert len(suggestion) >= 12