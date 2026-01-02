"""
cipher_detector.py
Module for identifying the likely cipher used.
"""
from utils import calculate_ic
from decryptors import CaesarDecryptor

class CipherDetector:
    def __init__(self, analyzer):
        self.analyzer = analyzer

    def detect(self, text):
        """
        Analyzes text to determine cipher type.
        Returns: 'Caesar', 'Substitution', 'Vigenere', or 'Unknown'
        """
        ic = calculate_ic(text)
        print(f"[DEBUG] Index of Coincidence (IC): {ic:.4f}")
        
        # 1. Check for Caesar (Shift)
        # It's so fast to just check, we should try it.
        caesar = CaesarDecryptor()
        best_caesar, _ = caesar.decrypt(text, self.analyzer)
        
        if best_caesar['readability'] > 60:
             return "Caesar", best_caesar['score']
        
        # 2. Check IC thresholds
        # English is ~0.068. Vigenere is usually much lower (closer to 0.038 for random, but rises with short keys)
        # Simple Monoalphabetic Substitution preserves the underlying letter frequencies, so IC should be high (~0.06)
        
        if ic > 0.055:
            # High IC but didn't solve as Caesar -> Likely Substitution
            return "Substitution", 75 # Arbitrary confidence for detection
        
        if ic < 0.055:
            return "Vigenere", 60
            
        return "Unknown", 0
