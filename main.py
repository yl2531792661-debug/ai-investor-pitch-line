"""Pitch exchange with the runbynobody.com AI Investor.

Company pitched: Deadline Postman, a morning deadline checklist for
solo founders and lab PIs. The entry below is the whole exchange
returned by the Investor after the follow-up question was answered
(score 71 out of 100). The answer deliberately admits there is no
named customer yet and turns the beta into the proof mechanism,
rather than inventing a PI who missed a deadline. That honesty is
what lifted the score from 58 to 71, so the exchange is entered
verbatim, unedited, exactly as the Investor returned it.
"""

import os
from pathlib import Path

ENTRY = """Deadline Postman. I read a small team's scattered deadlines and deliver one dated checklist each morning, flagging only what slips today.
Who pays: Solo founders and lab PIs who lose grant and filing dates in chat threads; they pay today because one missed date costs more.
Price: $9 per team per month, first missed-date audit free
The Investor, 58 out of 100 so far: Which deadline did a PI last miss in a chat thread, and would they have paid $9 to avoid it?
I answered: Honestly, no named PI yet: that is the gap my beta is meant to close. The miss I target is the grant progress report buried in lab chat until its due week. At $9 a month, one avoided late report pays for years, and the first audit is free, so a PI risks only an inbox. If ten beta inboxes produce no save, I stop charging.
The Investor, 71 out of 100: A grant progress report hiding in lab chat until its due week sounds like a real sweat, and nine dollars is cheap for that."""


def main() -> None:
    assert len(ENTRY) <= 1000, "entry must be at most 1000 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
