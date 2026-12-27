#!/usr/bin/env python3
"""make.fun entry: alarm-clock-excuse-dec28"""

TEXT = "Sorry I didn't ring at 7 a.m. — you set me for 7 p.m., so I spent all morning bravely waiting for tonight."

CANDIDATE_PATHS = ("/output/entry.txt", "./output/entry.txt")


def validate(text):
    """Assert text is 1–200 chars and a single line."""
    chars = len(text)
    assert 1 <= chars <= 200, f"Char count {chars} out of 1..200"
    assert "\n" not in text, "TEXT must be a single line"
    assert "\r" not in text, "TEXT must be a single line"
    return chars


def write_entry(text, paths):
    """Try each candidate path in order, creating dirs as needed."""
    import os
    for p in paths:
        try:
            with open(p, "w") as f:
                f.write(text)
            return p
        except (PermissionError, OSError):
            continue
    # Last resort: force the fallback
    fallback = paths[-1]
    os.makedirs(os.path.dirname(fallback) or ".", exist_ok=True)
    with open(fallback, "w") as f:
        f.write(text)
    return fallback


chars = validate(TEXT)
written = write_entry(TEXT, CANDIDATE_PATHS)
print(chars)
