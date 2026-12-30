"""make.fun bounty entry: one sentence of regret — the bus sailed past the
stop, and by 9:03 Priya had handed the promotion to Ben."""

import os

ENTRY = "My bus sailed past my stop, so at 9:03 Priya gave my promotion to Ben and sent the all-staff announcement."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()