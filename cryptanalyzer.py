"""
cryptanalyzer.py
Main entry point for the "Breaking the Code" cryptanalysis tool.
"""
import argparse
import sys
import os
import time
from utils import load_json, load_words
from language_analyzer import LanguageAnalyzer
from cipher_detector import CipherDetector
from decryptors import CaesarDecryptor, SubstitutionDecryptor, VigenereDecryptor

# Configuration
DATA_DIR = os.path.dirname(os.path.abspath(__file__))
WORDS_FILE = os.path.join(DATA_DIR, 'english_words.txt')
FREQ_FILE = os.path.join(DATA_DIR, 'letter_freq.json')

def main():
    parser = argparse.ArgumentParser(description="Breaking the Code - Intelligent Automated Cryptanalysis")
    parser.add_argument('--text', type=str, help="The encrypted text to analyze")
    parser.add_argument('--file', type=str, help="Path to a file containing encrypted text")
    parser.add_argument('--verbose', action='store_true', help="Show detailed analysis logs")
    
    args = parser.parse_args()
    
    # 1. Input Handling
    ciphertext = ""
    if args.text:
        ciphertext = args.text
    elif args.file:
        try:
            with open(args.file, 'r') as f:
                ciphertext = f.read().strip()
        except FileNotFoundError:
            print(f"[ERROR] File not found: {args.file}")
            return
    else:
        print("Please provide text using --text or --file")
        print("Example: python cryptanalyzer.py --text \"Wklv lv d whvw\"")
        return

    if not ciphertext:
        print("[ERROR] Input text is empty.")
        return

    print(f"\n{'='*60}")
    print(f"      Breaking the Code: Intelligent Cryptanalysis Tool")
    print(f"{'='*60}\n")
    print(f"[INFO] Analyizing input text ({len(ciphertext)} chars)...")

    # 2. Initialization
    print("[INFO] Loading language resources...")
    analyzer = LanguageAnalyzer(WORDS_FILE, FREQ_FILE)
    detector = CipherDetector(analyzer)

    # 2a. Pre-checks
    # Check if text is too short for reliable statistical analysis
    if len(ciphertext) < 30:
        print(f"[WARN] Input text is very short ({len(ciphertext)} chars). Statistical cryptanalysis may be inaccurate.")
        print("       (Recommended length: > 50 characters)")

    # Check if the text is ALREADY plaintext
    plaintext_score = analyzer.score_text_readability(ciphertext)
    if plaintext_score > 60:
        print(f"\n[ALERT] data appears to be UNENCRYPTED (Readability: {plaintext_score:.1f}%).")
        print(f"       Did you mean to encrypt this? The tool will try to crack it anyway...\n")
    
    # 3. Detection
    print("[INFO] Detecting cipher type...")
    cipher_type, confidence = detector.detect(ciphertext)
    print(f"[RESULT] Detected: Likely {cipher_type} cipher")
    
    # 4. Decryption Strategy
    decryptor = None
    if cipher_type == "Caesar":
         decryptor = CaesarDecryptor()
    elif cipher_type == "Substitution":
         decryptor = SubstitutionDecryptor()
    elif cipher_type == "Vigenere":
         decryptor = VigenereDecryptor()
         print("[INFO] Note: Vigenère support is experimental/limited.")
    else:
         print("[WARN] Unknown cipher type. Modeling as Substitution...")
         decryptor = SubstitutionDecryptor()
    
    # 5. Execution
    print(f"[INFO] Attempting decryption using {cipher_type} logic...")
    start_time = time.time()
    
    # Run decryption
    # For Substitution, we might want multiple starts if confidence is low, but keeping it simple.
    result, runners_up = decryptor.decrypt(ciphertext, analyzer)
    
    elapsed = time.time() - start_time
    
    # 6. Final Output
    print(f"\n{'='*20} ANALYSIS COMPLETE ({elapsed:.2f}s) {'='*20}")
    
    if result['confidence'] == 'FAIL':
        print(f"[FAILURE] Could not decrypt the message reliably.")
    else:
        print(f"\n[TOP CANDIDATE]")
        print(f"Cipher:      {cipher_type}")
        print(f"Confidence:  {result['confidence']}")
        print(f"Readability: {result['readability']:.1f}%")
        print(f"Score:       {result['score']:.1f}")
        if 'key' in result:
             print(f"Key/Shift:   {result['key']}")
        print("-" * 40)
        print(f"PLAINTEXT:   \"{result['plaintext']}\"")
        print("-" * 40)
        
        if runners_up:
            print(f"\n[RUNNER UP CANDIDATES]")
            for i, cand in enumerate(runners_up, 1):
                print(f"{i}. \"{cand['plaintext'][:50]}...\" (Score: {cand['score']:.1f})")

if __name__ == "__main__":
    main()
