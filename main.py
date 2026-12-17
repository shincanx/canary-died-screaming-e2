import os
from pathlib import Path

# Exactly three words before the parenthesis; the parenthetical is the
# escalation: the canary deployment failed loudly and was promoted anyway.
TEXT = "Canary Died Screaming (promoted to full rollout)"


def main():
    assert len(TEXT) <= 140
    assert len(TEXT.split("(", 1)[0].split()) == 3
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
