# Roman Numeral Converter

A Python-based utility that converts Roman numerals to integers and integers to Roman numerals.

## 🚀 Overview

This project implements bidirectional conversion between Roman numerals and decimal integers.

It supports standard Roman numeral symbols:

| Roman | Value |
|---|---:|
| I | 1 |
| V | 5 |
| X | 10 |
| L | 50 |
| C | 100 |
| D | 500 |
| M | 1000 |

The program can:

- Convert an integer into a Roman numeral
- Convert a Roman numeral into an integer
- Perform both conversions in a single program

## 🧠 How It Works

### Roman Numeral → Integer

The program processes the Roman numeral from right to left.

If the current value is smaller than the previously processed value, it is subtracted.

Otherwise, it is added.

For example:

```text
XIV

V = 5
I = 1 → subtract
X = 10 → add

10 - 1 + 5 = 14
