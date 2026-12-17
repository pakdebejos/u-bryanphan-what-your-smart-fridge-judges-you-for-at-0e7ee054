"""The Cheese Will Not Confess: one-line entry for make.fun.

The program writes exactly one line - the funniest single line a smart fridge drops in the group chat after the fourth 2 AM door opening - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 136 UTF-8 characters, inside the 1-180 gate.
"""
import os

LINE = 'Fourth visit at 2 AM and the cheese is still not going to confess, but sure, stare into my cold glow until it files a restraining order.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
