# Secret-lang

A short and simple **secret language translator** in Python.

This project lets you encode and decode text using a custom secret language with fun transformation rules.

---

## 🔐 Features

- **Encode** text into a “secret language”
  - Words with 3 or more letters: remove the first letter, put it at the end, then add 3 random letters at both the start and end.
  - Words with less than 3 letters: simply reverse the word. :contentReference[oaicite:1]{index=1}

- **Decode** text back to original
  - For short words: reverse them back.
  - For longer words: strip off the random letters and reconstruct the original word. :contentReference[oaicite:2]{index=2}

- Interactive command-line menu: choose `Encoding`, `Decoding`, or `Quit`. :contentReference[oaicite:3]{index=3}

---

## 🚀 Getting Started

### 🧾 Requirements

- Python 3.x installed on your system.

### 📦 Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/shadow190202/Secret-lang.git
