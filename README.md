# AI Translator App

A web-based AI translator built with Streamlit, LangChain, and OpenRouter's free model ('gpt-oss-20b:free') It supports translation between multiple languages, with buile-in language detection, error-handling for mismatched languages, and a download feature so as to download the translated script file in .txt format.

## Features
- Translate text from one selected language to another.
- Automatic language detection & validation against the selected source language.
- Error handling if source & target languages are tha same or if input doesn't match the source language.
- Download translated text as a .txt file.Supported languages : English, Spanish, French, German, Italian, Portuguese, Dutch, Russian, Chinese, Arabic, Hindi, Korean.

## Pre-requisites
- Python 3.10+
- OpenRouter API key (free tier available at https://openrouter.ai)
- Ubuntu(here) or similar environment of setup.

## Installation
1. Clone the repository:
git clone https://github.com/anushkaM04/ai-translator-app..git cd ai-translator-app

2. Create & activate a virtual environment:
python -m venv venv source venv/bin/activate

3. Install dependencies (create a 'requirements.txt' if not present):
pip install streamlit langchain langchain-openai python-dotenv

4. Create a '.env' file and add your OpenRouter API key:
OPENROUTER_API_KEY=your_api_key_here

## Usage
1. Run the app:
streamlit run translator_app.py

2. pen the app in your browser (usually at https://localhost:8501).
3. Enter text, select source and target languages, and click "translate".
4. Download the translation if successful

## Example 
- Input: "Hola mundo" (Source: Spanish, Target: English)
- Output: "Hello world"

## Troubleshooting
- If model doesn't handle space/special characters well, check the propmt in 'translator_app.py'.
- For rate limits, upgrade your OpenRouter plan or use a different model.

## License
MIT License (or choose your own)

## Contributing
Pull requests are welcome. For major changes, open an issue first.
