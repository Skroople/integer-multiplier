"""
multiplier_student.py (Starter Code)
"""

from __future__ import annotations
from alu import bitwise_add

STUDENT_NAME = ""
STUDENT_SURNAME = ""
STUDENT_ID = ""

MASK_32 = 0xFFFFFFFF
MASK_64 = 0xFFFFFFFFFFFFFFFF

def simulate_multiplier(multiplicand: int, multiplier: int) -> int:
    """
    Simulate a 32-cycle hardware sequential multiplier.
    """

    multiplicand &= MASK_32
    multiplier &= MASK_32

    product = 0
    multiplicand = multiplicand & MASK_64

    for cycle in range(32):
        lsb = multiplier & 1
        
        if lsb == 1:
            product = bitwise_add(product, multiplicand, 64)
            
        multiplicand = (multiplicand << 1) & MASK_64
        
        multiplier >>= 1

    return product & MASK_64