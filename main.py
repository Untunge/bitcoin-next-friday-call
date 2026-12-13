import os

LINE = (
    "Bitcoin closes next Friday at $50,640: $10B of Q4 long liquidations flushed "
    "leverage, so short covering into Dec 18 expiry pulls spot to $51k max pain."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
