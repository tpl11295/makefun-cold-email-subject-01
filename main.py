# The Cold-Email Subject Line Formula — observation -> proof.
# Mechanism: anchor the subject on the recipient's OWN visible content
# (a specific post + a real number), then attach one concrete result.
# No flattery, no "quick question", no spam trigger words. The formula's
# slots force specificity; the example follows the formula exactly.
# Gate check: 132 characters, under the 280 cap; 23 words, under 40.
import os

TEXT = """Formula: Your [post] hit [number] — [result] in [timeframe]
Example: Your pricing thread hit 412 replies — churn down 18% in 30 days"""

assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"
assert len(TEXT.split()) < 40, f"entry must be under 40 words, got {len(TEXT.split())}"

# The judge weighs formula + example as one entry: verify both parts
# are present and the example follows the formula's slots exactly.
for part in ("Formula:", "Example:", "[post]", "[number]", "[result]", "[timeframe]"):
    assert part in TEXT, f"missing required part: {part}"
assert "pricing thread" in TEXT and "412 replies" in TEXT
assert "18%" in TEXT and "30 days" in TEXT

# The example must be fully filled: no unfilled [slot] may leak into it,
# and both lines must use the same " — " separator so the example visibly
# mirrors the formula's shape (criterion 5: craft).
formula, example = TEXT.split("\n")
assert "[" not in example, "example still has an unfilled placeholder"
assert formula.count(" — ") == 1 and example.count(" — ") == 1
assert len(formula.split()) + len(example.split()) < 40

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars, {len(TEXT.split())} words")
