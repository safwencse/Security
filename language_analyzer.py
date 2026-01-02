"""
language_analyzer.py
Module for analyzing text to determine if it resembles English.
"""
import math
from utils import clean_text, get_letter_counts, ALPHABET

class LanguageAnalyzer:
    def __init__(self, words_file, freq_file):
        """
        Initializes the analyzer with word list and frequency data.
        """
        self.words = self._load_words(words_file)
        self.english_freq = self._load_freq(freq_file)
        
    def _load_words(self, filepath):
        try:
            with open(filepath, 'r') as f:
                return set(line.strip().lower() for line in f if line.strip())
        except Exception as e:
            print(f"[WARNING] Could not load words from {filepath}: {e}")
            return set()

    def _load_freq(self, filepath):
        import json
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"[WARNING] Could not load frequencies from {filepath}: {e}")
            return {}

    def score_text_readability(self, text):
        """
        Scores the text based on how many words are found in the dictionary.
        Returns a score between 0 and 100.
        """
        if not text:
            return 0.0
        
        # Split text into potential words, removing punctuation
        candidate_words = text.split()
        if not candidate_words:
            return 0.0
            
        match_count = 0
        total_words = 0
        
        for w in candidate_words:
            # clean punctuation from ends
            cleaned = "".join(filter(str.isalpha, w)).lower()
            if not cleaned:
                continue
            total_words += 1
            if cleaned in self.words:
                match_count += 1
            elif len(cleaned) > 1 and (cleaned.endswith('s') or cleaned.endswith('d')):
                 # Simple heuristic for plurals/past tense not in small dict
                 root = cleaned[:-1]
                 if root in self.words:
                     match_count += 1
        
        if total_words == 0:
            return 0.0
            
        return (match_count / total_words) * 100.0

    def score_letter_frequency(self, text):
        """
        Compares letter frequency of text to standard English.
        Lower chi-squared score is better (closer match).
        We invert this to return a confidence 0-100 logic.
        """
        text_clean = clean_text(text)
        n = len(text_clean)
        if n == 0:
            return 0.0
        
        counts = get_letter_counts(text_clean)
        observed = {k: v/n * 100 for k, v in counts.items()} # percentage
        
        # Chi-squared statistic
        chi_squared = 0.0
        for char in ALPHABET:
            o = observed.get(char, 0)
            e = self.english_freq.get(char.upper(), 0)
            if e > 0:
                chi_squared += ((o - e) ** 2) / e
            else:
                chi_squared += o ** 2 # penalty if expected is 0 (shouldn't happen for standard alphabet)

        # Chi-squared can range from 0 (perfect) to thousands.
        # We map 0 -> 100, high -> 0.
        # A chi-squared of 0 is perfect. A chi-squared of > 100 is bad.
        # Empirically, < 30 is often English.
        
        score = max(0, 100 - chi_squared) 
        return score
    
    def calculate_combined_score(self, text):
        """
        Combines dictionary match (higher weight) and frequency score.
        """
        readability = self.score_text_readability(text)
        freq_score = self.score_letter_frequency(text)
        
        # If readability is high, it's very likely correct.
        # Frequency is a backup for short texts or poor dictionary coverage.
        
        # Weighting: 70% readability, 30% frequency
        final_score = (readability * 0.7) + (freq_score * 0.3)
        return final_score, readability, freq_score
