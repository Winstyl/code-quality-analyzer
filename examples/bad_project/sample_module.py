"""Example module used to demonstrate the analyzer's detectors.

This file intentionally contains several quality issues so that running the
analyzer against `examples/bad_project` produces a non-empty report.
"""

import os
import sys
import json


def do_everything(a, b, c, d, e, f):
    # TODO: split this function into smaller pieces
    total = 0
    for i in range(a):
        for j in range(b):
            for k in range(c):
                total += i + j + k
    try:
        result = a / d
    except:
        pass
    if a > 0:
        if b > 0:
            if c > 0:
                print("nested")
    return total + result


class BigClass:
    def __init__(self):
        self.one = 1
        self.two = 2
        self.three = 3
        self.four = 4
        self.five = 5
        self.six = 6
        self.seven = 7
        self.eight = 8
        self.nine = 9
        self.ten = 10
        self.eleven = 11
        self.twelve = 12
        self.thirteen = 13
        self.fourteen = 14
        self.fifteen = 15
        self.sixteen = 16
        self.seventeen = 17
        self.eighteen = 18
        self.nineteen = 19
        self.twenty = 20
        self.twentyone = 21
        self.twentytwo = 22
        self.twentythree = 23
        self.twentyfour = 24
        self.twentyfive = 25


def duplicate_block():
    value = compute(1)
    value = compute(2)
    value = compute(3)
    value = compute(4)
    value = compute(5)
    value = compute(6)
    return value


def duplicate_block_copy():
    value = compute(1)
    value = compute(2)
    value = compute(3)
    value = compute(4)
    value = compute(5)
    value = compute(6)
    return value


def compute(n):
    return n * 2
