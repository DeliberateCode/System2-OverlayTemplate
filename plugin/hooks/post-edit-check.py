#!/usr/bin/env python3
"""Example PostToolUse hook for the overlay template.

Replace this script with your domain-specific post-edit validation.
Hook scripts must use Python 3.8+ stdlib only — no third-party imports.

Exit 0 to allow the tool call to proceed.
Exit non-zero to block it (the agent sees the hook's stderr as the reason).
"""

import json
import sys


def main():
    # The hook receives tool call context on stdin as JSON.
    data = json.load(sys.stdin)

    # Example: inspect the tool name and result.
    # tool_name = data.get("tool_name", "")
    # tool_input = data.get("tool_input", {})

    # Replace this with your domain-specific check.
    # To block: print a reason to stderr and exit non-zero.
    # To allow: exit 0 (the default).

    sys.exit(0)


if __name__ == "__main__":
    main()
