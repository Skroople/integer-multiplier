"""
codec_student.py (Student TODO)
"""

from __future__ import annotations

MASK_32 = 0xFFFFFFFF
MASK_64 = 0xFFFFFFFFFFFFFFFF

def decode_u32(token: str) -> int:
    """Convert a binary string into an *unsigned 32-bit* value."""
    value = int(token, 2)
    return value & MASK_32

def decode_test_case_file(contents: str) -> tuple[int, int]:
    """Parse the contents of a test case file and return (a, b)."""
    parts = contents.split()
    
    if len(parts) != 2:
        raise ValueError(f"Expected exactly 2 binary strings, got {len(parts)}")
    
    a = decode_u32(parts[0])
    b = decode_u32(parts[1])
    
    return a, b

def encode_u64(value: int) -> str:
    """Convert an integer into the exact output string for the grader."""
    masked_val = value & MASK_64
    return f"{masked_val:064b}"