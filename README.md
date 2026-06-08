# 📄 Plagiarism Detector Using String Matching Algorithms

## Overview

This project is a plagiarism detection system developed using Python and classic string matching algorithms. The system compares an original document with a submitted document, identifies matching content, calculates similarity percentage, and generates a plagiarism report.

The project demonstrates important Data Structures and Algorithms (DSA) concepts such as string matching, hashing, sliding window techniques, and pattern searching.

---

## Features

* Compare two text documents
* Text preprocessing and cleaning
* Similarity percentage calculation
* Exact sentence matching
* KMP (Knuth-Morris-Pratt) Algorithm implementation
* Rabin-Karp Algorithm implementation
* Plagiarism status classification
* Report generation
* Interactive Streamlit user interface
* Download plagiarism report

---

## Algorithms Used

### 1. KMP (Knuth-Morris-Pratt)

KMP is an efficient pattern matching algorithm that uses an LPS (Longest Prefix Suffix) array to avoid unnecessary character comparisons.

**Time Complexity:** O(n + m)

---

### 2. Rabin-Karp

Rabin-Karp uses rolling hash values to compare patterns efficiently.

**Average Time Complexity:** O(n + m)

**Worst Case Complexity:** O(n × m)

---

### 3. Similarity Analysis

Python's SequenceMatcher is used to calculate similarity between the original and submitted documents.

---

## Project Structure

```text
Plagiarism-Detector-String-Matching/
│
├── documents/
│   ├── original.txt
│   └── submitted.txt
│
├── outputs/
│
├── src/
│   ├── file_handler.py
│   ├── preprocess.py
│   ├── naive_match.py
│   ├── kmp.py
│   ├── rabin_karp.py
│   ├── similarity.py
│   ├── report_generator.py
│   └── match_extractor.py
│
├── images/
│
├── app.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Plagiarism-Detector-String-Matching.git

cd Plagiarism-Detector-String-Matching
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

### Streamlit Application

```bash
streamlit run app.py
```

Open the URL displayed in the terminal.

Example:

```text
http://localhost:8501
```

---

## Sample Input

### Original Document

```text
Data Structures are important for efficient programming.

Algorithms help solve problems efficiently.

Python is widely used in software development.
```

### Submitted Document

```text
Data Structures are important for efficient programming.

Algorithms help solve problems efficiently.

Machine learning is becoming popular.
```

---

## Sample Output

```text
Plagiarism Percentage: 80.29%

Status: High Plagiarism

Matched Sentences:

✓ Data Structures are important for efficient programming

✓ Algorithms help solve problems efficiently
```

---

## Screenshots

### Project Structure

Add screenshot:

```text
images/project_structure.png
```

### User Interface

Add screenshot:

```text
images/final_ui.png
```

### Generated Report

Add screenshot:

```text
images/report_output.png
```

---

## Learning Outcomes

Through this project, the following concepts were implemented:

* String Matching Algorithms
* Pattern Searching
* Hashing
* Sliding Window Technique
* File Handling
* Text Processing
* Similarity Analysis
* Report Generation
* Streamlit Frontend Development

---

## Future Improvements

* PDF document support
* DOCX document support
* Multiple document comparison
* Semantic similarity detection
* AI-based plagiarism detection
* Highlight copied content visually
* Database integration
* User authentication

---

## Author

Samreen Begum 
