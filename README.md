# File Summarizer CLI

A command-line tool that reads a text file and prints a short summary using the Google Gemini API.

## Features

- Summarizes any plain-text file to roughly one-third of its length including the main topics
- Retries up to 3 times if the API request fails
- Request timeout so the program never hangs forever
- Clear error messages for an empty file, or a missing API key
- Loading spinner while the summary is being generated
- Shows how long the request took

## Requirements

- Python 3 (developed on Python 3.13.5)
- A Gemini API key, which you can get from Google AI Studio

## Setup

1. Clone the repository:

```bash
git clone https://github.com/tazim1206/file-summarizer-cli.git
cd file-summarizer-cli
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Create a file named `.env` in the project folder and add your key:

```
GEMINI_API_KEY=your_key_here
```

The `.env` file is listed in `.gitignore`, so your key is never uploaded to GitHub. Never share it or commit it.

## Usage

```bash
python main.py sample.txt
```

Example output:

```
Time taken = 5.45 seconds

Artificial intelligence and modern technology are transforming our daily lives by processing vast amounts of data to
recognize patterns, make predictions, and solve complex problems. This technology drives everyday conveniences like
voice assistants and navigation, while also revolutionizing industries such as healthcare, finance, education,
manufacturing, and agriculture. However, this rapid advancement introduces significant challenges, including data
privacy concerns, accuracy issues, algorithmic bias, and changing employment landscapes. Addressing these problems
requires essential human oversight, ethical design, and clear regulations. Ultimately, when combined with human
judgment and strong digital skills, AI can automate repetitive tasks and empower people to focus on creative work,
making its true societal value dependent on thoughtful development and application.
```

Run `python main.py --help` to see all options.

## How It Works

1. Reads the text file given on the command line
2. Checks that the API key is set and the file is not empty
3. Sends the text to the Gemini API with a summarizing prompt
4. If the request fails, waits 5 seconds and tries again (up to 3 attempts)
5. Prints the summary and the time taken

## Built With

- Python
- [Typer](https://typer.tiangolo.com) for the command-line interface
- [Rich](https://github.com/Textualize/rich) for the spinner
- [python-dotenv](https://github.com/theskumar/python-dotenv) for loading the API key
- Google Gemini API (`google-genai`)

