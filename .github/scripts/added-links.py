"""Print the links on lines a pull request adds to README.md, as a Markdown list.

Usage: python3 added-links.py <base-sha> <head-sha>

Only reads the diff, so it is safe to run on untrusted pull requests.
"""

import re
import subprocess
import sys

LINK = re.compile(r"\]\((https?://[^)\s<>]+)\)")


def added_links(diff):
    lines = (line for line in diff.splitlines() if line.startswith("+") and not line.startswith("+++ "))
    # dict.fromkeys drops duplicates but keeps the order.
    return list(dict.fromkeys(url for line in lines for url in LINK.findall(line)))


if __name__ == "__main__":
    base, head = sys.argv[1:]
    diff = subprocess.run(["git", "diff", "--unified=0", f"{base}...{head}", "--", "README.md"],
                          capture_output=True, text=True, check=True).stdout
    for url in added_links(diff):
        print(f"- <{url}>")
