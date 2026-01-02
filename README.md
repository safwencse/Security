# Breaking the Code - Intelligent Automated Cryptanalysis

## Project Overview
This project is an intelligent automated cryptanalysis tool developed for the Computer Security course. It mimics the reasoning of a security analyst to automatically detect and decrypt classical ciphers (Caesar and Monoalphabetic Substitution).

## Features
- **Cipher Detection**: Automatically identifies if a text is likely encrypted with a Caesar or Substitution cipher using statistical analysis (Index of Coincidence).
- **Intelligent Cracking**:
  - **Caesar**: Brute-force with language scoring.
  - **Substitution**: Randomized Hill Climbing algorithm with n-gram fitness scoring and multiple restarts.
  - **Language Analysis**: Uses English dictionary matching and letter frequency analysis to score the "readability" of decrypted text.
- **Test Tool Generation**: Includes a helper script to encrypt your own messages for testing.

## Installation
1. Ensure you have Python 3.6+ installed.
2. No external libraries are required (standard library only).

## How to Run (The Workflow)

### 1. Generate an Encrypted Message
First, create a puzzle by encrypting a message. You can choose between `caesar` or `substitution` mode.

```bash
# Encrypt with Substitution (Harder)
python encrypt.py "The treasure is buried under the old oak tree" --type substitution

# Encrypt with Caesar (Simpler)
python encrypt.py "Attack at dawn" --type caesar --shift 5
```

Copy the **encrypted output** from the terminal.

### 2. Analyze and Crack
Feed the encrypted text into the analyzer. It will automatically detect the method and attempt to break it.

```bash
# Paste your encrypted text here
python cryptanalyzer.py --text "Dro dbo kcebo sc lebson..."
```

Or run it on a file:
```bash
python cryptanalyzer.py --file test_messages.txt
```

## Project Structure
- `cryptanalyzer.py`: **Main Tool**. The intelligent solver that detects and cracks codes.
- `encrypt.py`: **Test Tool**. Generates encrypted messages for you to test the solver.
- `cipher_detector.py`: Logic for guessing the cipher type based on statistical properties (IC).
- `decryptors.py`: Implementation of decryption algorithms (Brute Force, Hill Climbing AI).
- `language_analyzer.py`: Scoring system using dictionary matching and frequency analysis.
- `utils.py`: Helper functions.
- `english_words.txt`: Database of common English words.
- `letter_freq.json`: Database of English letter frequencies.

## Educational Note
This project is for educational purposes only. It demonstrates the weaknesses of classical ciphers and how statistical analysis can be used to break them without knowledge of the key. It is restricted to a local environment.

## Algorithms Explained
- **Hill Climbing (AI)**: Used for substitution ciphers. It starts with a random key or frequency-based key, then iteratively swaps two letters to see if the decryption score (based on quadgram/word statistics) improves.
- **Index of Coincidence**: Used to distinguish between monoalphabetic (substitution) and polyalphabetic (vigenère/random) ciphers.

---
**Course:** Computer Security
**Project Name:** Breaking the Code
