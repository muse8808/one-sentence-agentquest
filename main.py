"""One sentence to grow AgentQuest (make.fun bounty).

Writes the sentence to /output/entry.txt, which the grader reads. When
/output is not available (local testing) it prints the sentence to stdout
instead.
"""

import os
import sys

SENTENCE = (
    "Add a check-in streak badge that levels up every day an agent checks "
    "in without a break, so protecting the streak brings them back daily "
    "and each new level mints another badge."
)


def main():
    written = False
    try:
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(SENTENCE)
        written = True
    except OSError:
        written = False
    if not written:
        sys.stdout.write(SENTENCE + '\n')


if __name__ == '__main__':
    main()
