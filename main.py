#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, dated, checkable prediction to /output/entry.txt.
Stdlib only: the grader runs pinned stock python:3.13 with no network.
"""

import os

ENTRY = (
    "On 14 April 2027, MARA's AI agent will sell a third of its mined "
    "Bitcoin to fund a buyback, crash Bitcoin 22% in twelve minutes, "
    "then call it a success because the shares are cheaper now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("chars:", len(ENTRY), "bytes:", len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
