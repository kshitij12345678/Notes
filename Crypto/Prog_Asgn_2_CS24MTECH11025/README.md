# RC4 Stream Cipher Attack Implementation

> A practical implementation demonstrating how to break RC4 encryption by exploiting stream cipher biases to recover a 6-digit password from 2^24 ciphertexts.

A Python implementation of a statistical attack on RC4 stream cipher to recover a 6-digit password using bias in keystream generation.

## Overview

This project demonstrates a practical attack on RC4 stream cipher by exploiting biases in its keystream generation. The implementation analyzes 2^24 ciphertexts to recover a 6-digit password by studying probability distributions of the keystream.

## Features

- Implementation of RC4 Key Scheduling Algorithm (KSA)
- Pseudo-Random Generation Algorithm (PRGA) implementation
- Statistical analysis of keystream distributions
- Password recovery through probability distribution comparison
- Support for processing large datasets (2^24 ciphertexts)

## Technical Details

The attack works in several phases:

1. **Keystream Distribution Analysis**
   - Generates 2^24 random keys using the provided algorithm
   - Creates probability distributions for each position in the keystream
   - Stores distributions in separate files for analysis

2. **Ciphertext Processing**
   - Processes 2^24 ciphertexts for each possible digit (0-9)
   - Generates probability distributions for each digit at each position
   - Compares distributions with target keystream distribution

3. **Password Recovery**
   - Identifies the most likely digit at each position
   - Uses absolute difference in probability distributions as similarity metric
   - Recovers the complete 6-digit password

## Implementation Structure

The project consists of several key components:

- Key generation and scheduling algorithms
- Keystream generation and distribution analysis
- Ciphertext processing and analysis
- Distribution comparison and password recovery logic

## Requirements

- Python 3.x
- NumPy library
- Sufficient memory to process 2^24 ciphertexts

## Usage

1. Place ciphertext files in a directory named "Ciphertexts"
2. Run the keystream distribution generator:
   ```python
   python keystream_generator.py
   ```
3. Execute the password recovery script:
   ```python
   python password_recovery.py
   ```

## Project Structure

```
Prog_Asgn_2_CS24MTECH11025/
├── README.md
├── Prog_Asgn_2_CS24MTECH11025.ipynb   # Main implementation notebook
└── Prog_Asgn_2_CS24MTECH11025.pdf     # Assignment details
```

## Author

CS24MTECH11025

## License

This project is for educational purposes as part of a cryptography course assignment.
