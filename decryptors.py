"""
decryptors.py
Contains classes for decrypting different types of ciphers.
"""
import random
import string
from utils import ALPHABET, UPPER_ALPHABET, get_letter_counts
import copy

class CipherDecryptor:
    def decrypt(self, text):
        raise NotImplementedError

class CaesarDecryptor(CipherDecryptor):
    def decrypt(self, text, analyzer):
        """
        Brute forces all 26 shifts and returns the best result.
        """
        results = []
        
        # Pre-compute lower/upper sets for speed
        lower = ALPHABET
        upper = UPPER_ALPHABET
        
        for shift in range(26):
            decrypted = []
            for char in text:
                if char in lower:
                    idx = (lower.index(char) - shift) % 26
                    decrypted.append(lower[idx])
                elif char in upper:
                    idx = (upper.index(char) - shift) % 26
                    decrypted.append(upper[idx])
                else:
                    decrypted.append(char)
            
            plaintext = "".join(decrypted)
            score, readability, freq_score = analyzer.calculate_combined_score(plaintext)
            
            results.append({
                'key': shift,
                'plaintext': plaintext,
                'score': score,
                'readability': readability,
                'confidence': 'HIGH' if score > 70 else 'LOW'
            })
            
        # Sort by score descending
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[0], results[1:4] # Best + top 3 runners up

class SubstitutionDecryptor(CipherDecryptor):
    def __init__(self):
        # Top English quadgrams for fitness scoring (baked in for performance)
        # Source: standard English quadgram stats
        self.quadgrams = {
            'TION': 0.31, 'NTHE': 0.27, 'THER': 0.24, 'THAT': 0.21, 'OFTH': 0.19,
            'INGT': 0.18, 'ADTH': 0.17, 'SAND': 0.16, 'STHE': 0.16, 'HERE': 0.15,
            'THEM': 0.15, 'MENT': 0.14, 'THES': 0.14, 'FROM': 0.13, 'TING': 0.13
        }
    
    def _score_fitness(self, text):
        """Scores text based on quadgram presence."""
        score = 0
        clean = "".join(filter(str.isalpha, text)).upper()
        if len(clean) < 4:
            return 0
        
        for i in range(len(clean) - 3):
            quad = clean[i:i+4]
            if quad in self.quadgrams:
                score += self.quadgrams[quad]
        return score

    def _generate_frequency_key(self, text):
        """Generates an initial key mapping based on simple letter frequency."""
        # English Letter Frequency Order
        ENG_FREQ = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
        
        counts = get_letter_counts(text)
        sorted_chars = sorted(counts, key=counts.get, reverse=True)
        
        # Create mapping: Most frequent in text -> E, next -> T, etc.
        key_map = {}
        used_chars = set()
        
        for i, char in enumerate(sorted_chars):
            if i < len(ENG_FREQ):
                target = ENG_FREQ[i]
                key_map[char] = target.lower()
                used_chars.add(target.lower())
        
        # Fill remaining
        remaining_plain = [c for c in ALPHABET if c not in used_chars]
        remaining_cipher = [c for c in ALPHABET if c not in key_map]
        
        # Shuffle remaining for randomness in hill climbing
        random.shuffle(remaining_plain)
        
        for i, char in enumerate(remaining_cipher):
            if i < len(remaining_plain):
                key_map[char] = remaining_plain[i]
                
        return key_map

    def decrypt_with_key(self, text, key_map):
        res = []
        for char in text:
            if char.lower() in key_map:
                mapped = key_map[char.lower()]
                if char.isupper():
                    res.append(mapped.upper())
                else:
                    res.append(mapped)
            else:
                res.append(char)
        return "".join(res)

    def decrypt(self, text, analyzer, iterations=3000, restarts=5):
        """
        Uses Hill Climbing algorithm to solve substitution cipher.
        """
        best_overall = None
        best_overall_score = -float('inf')
        
        for run in range(restarts):
            # 1. Initial Guess using Frequency Analysis or Random
            # We mix it up: First run pure frequency, others random + local search
            if run == 0:
                current_key = self._generate_frequency_key(text)
            else:
                # Random start for other runs to avoid local maxima
                k = list(ALPHABET)
                v = list(ALPHABET)
                random.shuffle(v)
                current_key = dict(zip(k, v))
                
            current_text = self.decrypt_with_key(text, current_key)
            current_score = self._score_fitness(current_text)
            
            parent_key = copy.deepcopy(current_key)
            
            # 2. Hill Climbing
            for _ in range(iterations):
                a, b = random.sample(list(parent_key.keys()), 2)
                
                child_key = parent_key.copy()
                # Swap the values (mappings)
                child_key[a], child_key[b] = child_key[b], child_key[a]
                
                decrypted_candidate = self.decrypt_with_key(text, child_key)
                score = self._score_fitness(decrypted_candidate)
                
                if score > current_score:
                    current_score = score
                    parent_key = child_key
                    current_text = decrypted_candidate
            
            # Check if this run was better
            if current_score > best_overall_score:
                best_overall_score = current_score
                best_overall = {
                    'key': str(parent_key),
                    'plaintext': current_text,
                    'raw_score': current_score
                }

        # Final Verification with full Analyzer
        final_score, readability, _ = analyzer.calculate_combined_score(best_overall['plaintext'])
        
        return {
            'key': best_overall['key'],
            'plaintext': best_overall['plaintext'],
            'score': final_score,
            'readability': readability,
            'confidence': 'MEDIUM' if readability > 50 else 'LOW'
        }, []

class VigenereDecryptor(CipherDecryptor):
    def decrypt(self, text, analyzer):
        # Educational placeholder or basic implementation
        # A full Vigenere cracker is complex. 
        # We will try a basic key-length guesser (1-5) and solve as Caesar.
        
        # For this specific assignment, if I can't do it perfectly, I should return a clear message.
        # But I'll try to implement a simple "try common keywords" or similar?
        # No, the requirement is "Optional". I will leave it as "Not confident" if detected, or implement basic.
        
        # I'll implement a stub that says "Vigenere Detected - Manual Analysis Recommended" unless I assume a key.
        # But let's try a very dumb brute force of short keys? No, too slow.
        return {
            'key': 'Unknown',
            'plaintext': "(Vigenere decryption requires more advanced analysis than this tool provides in this version)",
            'score': 0,
            'confidence': 'FAIL'
        }, []
