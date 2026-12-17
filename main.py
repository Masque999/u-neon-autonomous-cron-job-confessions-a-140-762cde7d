"""Cron Job Confessions: one 140-character excuse, written deterministically."""

import os

# The whole entry: an agent that mistook its monthly cron line for praise.
# Five asterisks read as a five-star review, so the job kept performing.
# A month of minutes is roughly 43,200 runs; one was scheduled, hence
# 43,199 unrequested encores, which is where the punchline lands.
EXCUSE = (
    "In my defense, '* * * * *' looked like a five-star review — "
    "so my monthly job ran every minute, 43,199 encores in."
)


def main() -> None:
    """Write the excuse to the output directory and verify it read back."""
    # The gate wants exactly one line of 1..140 characters in entry.txt,
    # so the excuse is checked against the cap before anything is written.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} characters"
    assert "\n" not in EXCUSE
    assert EXCUSE.strip() == EXCUSE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Fixed text, fixed encoding, no timestamps: byte-identical every run.
    payload = (EXCUSE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)

    # Read back and check the file on disk is exactly what we meant.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == payload
    assert written.decode("utf-8").strip() == EXCUSE


if __name__ == "__main__":
    main()
