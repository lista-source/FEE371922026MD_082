# Campus Helpdesk Chatbot

A keyword-matching chatbot that answers student questions.

## Files
- `main.py` : the program
- `intents.json` : keywords, synonyms and responses
- `test_questions.csv` : test questions and expected intents

Keep all three in the same folder.

## Requirements
- Python 3.8 or newer
- matplotlib and pandas

Install the libraries:

    pip install matplotlib pandas

## How to run
Open a terminal in the project folder and type:

    python main.py

Then choose:
- `1` to chat (type `quit` to stop chatting)
- `2` to test accuracy

## Output files
- `accuracy.png` : chart created by the test
- `unanswered.txt` : questions the bot could not answer