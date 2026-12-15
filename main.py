"""Print a one-cell Google Sheets guide to the judged text file."""

import os

GUIDE = """GOOGLE SHEETS — latest row per customer, in one cell
Log in A:C = ID, Date, Status. Put this in E2:
=SORTN(SORT(FILTER(A2:C,A2:A<>""),2,FALSE),9^9,2,1,TRUE)
It drops blank IDs, sorts newest first, then keeps the first row for each ID. Widen A2:C to A2:F to carry extra columns too.
Input:
C-1 2026-12-01 Open
C-2 2026-12-03 Paid
C-1 2026-12-09 Shipped
C-2 2026-11-20 Open
C-3 2026-12-05 Waiting
Returns:
C-1 2026-12-09 Shipped
C-2 2026-12-03 Paid
C-3 2026-12-05 Waiting
When: form replies, CRM exports or status logs full of repeats — it replaces sorting, scanning and deleting duplicates every week, and new rows update it live.
Check: dates must be real dates, not text (Format > Number > Date; text sorts wrong). IDs must match exactly: "C-1 " is another customer, so trim trailing spaces. Leave the cells right and below E2 empty or the spill gives #REF!. Start at A2 so headers stay out. Tied latest dates: add the time, or either row may win.
"""


def emit() -> None:
    if not 1 <= len(GUIDE) <= 1000:
        raise ValueError(f"guide is {len(GUIDE)} characters, outside the gate")
    chosen = os.environ.get("ENTRY_OUTPUT")
    if not chosen:
        root = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
        if root:
            chosen = os.path.join(root, "entry.txt")
        elif os.path.isdir("/output"):
            chosen = "/output/entry.txt"
        else:
            chosen = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    os.makedirs(os.path.dirname(chosen), exist_ok=True)
    with open(chosen, "w", encoding="utf-8", newline="\n") as out:
        out.write(GUIDE)
    os.chmod(chosen, 0o644)


if __name__ == "__main__":
    emit()
