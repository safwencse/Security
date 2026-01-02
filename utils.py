"""
utils.py
Helper functions and constants for the Cryptanalysis Project.
"""
import json
import os
import sys

# Constants
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def load_json(filepath):
    """Loads a JSON file."""
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[ERROR] File not found: {filepath}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"[ERROR] Invalid JSON in file: {filepath}")
        sys.exit(1)

def load_words(filepath):
    """Loads a list of words from a text file."""
    try:
        with open(filepath, 'r') as f:
            words = set(line.strip().lower() for line in f if line.strip())
        return words
    except FileNotFoundError:
        print(f"[ERROR] File not found: {filepath}")
        # Return empty set to avoid immediate crash, but logic will fail later if not handled.
        return set()

def clean_text(text):
    """
    Removes non-alphabetic characters and converts to lowercase
    for frequency analysis.
    """
    return "".join([c.lower() for c in text if c.isalpha()])

def get_letter_counts(text):
    """Returns a dictionary of letter counts in the text."""
    text = clean_text(text)
    counts = {char: 0 for char in ALPHABET}
    for char in text:
        if char in counts:
            counts[char] += 1
    return counts

def calculate_ic(text):
    """
    Calculates the Index of Coincidence (IC) for a text.
    IC is the probability that two randomly selected letters are the same.
    English text usually has IC around 0.068.
    Random text (polyalphabetic) has IC around 0.038.
    """
    text = clean_text(text)
    n = len(text)
    if n <= 1:
        return 0.0
    
    counts = get_letter_counts(text)
    numerator = sum(v * (v - 1) for v in counts.values())
    denominator = n * (n - 1)
    
    return numerator / denominator
