"""
encrypt.py
A simple tool to ENCRYPT messages so you can test the Cryptanalyzer.
"""
import argparse
import random
import sys

ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def caesar_encrypt(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            c_idx = (ord(char) - start + shift) % 26
            result.append(chr(start + c_idx))
        else:
            result.append(char)
    return "".join(result)

def substitution_encrypt(text):
    # Create a random key
    key_chars = list(ALPHABET)
    random.seed() # Random seed
    random.shuffle(key_chars)
    
    mapping = dict(zip(ALPHABET, key_chars))
    # Add upper case support
    for k, v in list(mapping.items()):
        mapping[k.upper()] = v.upper()
    
    result = []
    for char in text:
        if char in mapping:
            result.append(mapping[char])
        else:
            result.append(char)
    
    return "".join(result)

def main():
    parser = argparse.ArgumentParser(description="Encrypt messages for testing.")
    parser.add_argument("text", help="The message to encrypt")
    parser.add_argument("--type", choices=["caesar", "substitution"], default="caesar", help="Cipher type")
    parser.add_argument("--shift", type=int, default=3, help="Shift amount for Caesar (default: 3)")
    
    args = parser.parse_args()
    
    encrypted = ""
    if args.type == "caesar":
        encrypted = caesar_encrypt(args.text, args.shift)
        print(f"[INFO] Encrypted with Caesar (Shift {args.shift})")
    elif args.type == "substitution":
        encrypted = substitution_encrypt(args.text)
        print(f"[INFO] Encrypted with Random Substitution")
        
    print("-" * 40)
    print(encrypted)
    print("-" * 40)

if __name__ == "__main__":
    main()
