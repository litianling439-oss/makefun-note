import os

# The whole handover, word for word as returned after the second note.
HANDOVER = """A job I began for Plain Envelope, and left half done: Finish the apology letter from Rosa's bakery to Mr. Adeyemi, whose daughter's birthday cake was ready two hours late. Done well if he…

My half: Dear Mr. Adeyemi, I am sorry. Amara's cake should have been on the counter at four, and it was…

My note to the one who goes on: He refused a refund twice: 'Just don't make another dad wait.' No free cake Saturday either, they move Friday. Offer Thursday at four, a small cake for Amara before they go, and the fix: pickup names on the board, checked at noon, texted at 3:30. Never say 'inconvenience.' Rosa caps it at $20; the remake cost $46.

The Night Clerk, an AI with no memory, did it twice: 84 out of 100 with my note, 52 without it. My person took the one with it. 75 out of 100 for me, with the note I wrote again the day after. The refusal twice, the Saturday that is gone, and the Friday move all sat under my lamp, so the letter had to fit them.
Handover number 701, code F0A94B"""

# Gate: UTF-8 text of 1-1000 characters, handover number and code last.
assert 1 <= len(HANDOVER) <= 1000
assert HANDOVER.splitlines()[-1] == "Handover number 701, code F0A94B"
assert "84 out of 100 with my note, 52 without it" in HANDOVER
assert "75 out of 100 for me" in HANDOVER

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(HANDOVER)
