#!/usr/bin/env python3
"""No-op PostToolUse declaration example; System2 compose does not register it."""

import json
import sys


if __name__ == "__main__":
    # A host invokes a registered hook with a JSON event on stdin. This example
    # deliberately makes no changes and does not claim to enforce a policy.
    json.load(sys.stdin)
