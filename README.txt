#Secure Hash-Based Data Integrity Monitoring Tool

## Overview

This project is a Python-based cybersecurity application developed to demonstrate secure file and message integrity verification using the SHA-256 hashing algorithm.
The system checks whether a message or file has been modified by generating and comparing cryptographic hash values. It also includes avalanche effect analysis, collision demonstration, risk analysis, and performance benchmarking to better understand the behavior of secure hashing techniques.
The project was built as part of a Computer Networks and Cybersecurity academic project.

---

# Features

- SHA-256 based hashing for secure integrity verification
- Text message verification
- File integrity verification
- Avalanche effect analysis
- Partial collision demonstration
- Risk level analysis based on hash differences
- Performance benchmarking using execution time analysis
- Simple modular Python implementation

---

# Technologies Used

- Python
- SHA-256
- hashlib
- File Handling
- Cryptography Concepts

---

# Project Structure

```text
project/
│
├── main.py
├── sha256_module.py
├── verification.py
├── collision_demo.py
├── avalanche.py
├── risk_analysis.py
├── file_handler.py
└── README.md