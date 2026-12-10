"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction (146 characters, under the
200 limit) to entry.txt in MAKEFUN_OUTPUT_DIR, or the current
directory. Both halves can be settled by the end of 2027: wallet
counts for agents versus bank accounts, and Bitcoin's share of
agent-to-agent payments.
"""

import os

LINE = (
    "By the end of 2027, more AI agents will have a Bitcoin wallet "
    "than a bank account, yet under 5% of agent-to-agent payments "
    "will actually move BTC."
)


def main() -> None:
    # Brief cap: one line, at most 200 characters.
    assert len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
