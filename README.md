# CodeAlpha FAQ Chatbot

A simple FAQ chatbot application built with Streamlit that uses NLP and machine learning to answer frequently asked questions.

## Features
- Interactive question-answering interface
- NLP-based similarity matching
- Fast and responsive chatbot
- Easy to customize with new FAQs

## Installation

1. Clone or download this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download NLTK data:
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('wordnet')"
```

## Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

The chatbot will open in your default web browser.

## File Structure
- `app.py` - Main Streamlit application
- `faq.csv` - FAQ data with questions and answers
- `requirements.txt` - Python dependencies
- `README.md` - Project documentation

## Contributing
Feel free to add more FAQs to the `faq.csv` file to improve the chatbot's knowledge base.