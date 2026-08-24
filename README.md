# NLP Flowchart Generator

An AI-powered application that converts natural language process descriptions into structured flowcharts.

Instead of manually designing a flowchart, users can describe a process in plain English. The application analyzes the description using **Gemini AI**, identifies processes and decision points, and generates a visual flowchart automatically.

## Features

* 🧠 **Natural Language Processing** – Understands process descriptions written in plain English.
* 🤖 **AI-Powered Parsing** – Uses Google's Gemini API to identify steps and decision points.
* 🔀 **Decision Handling** – Supports conditions such as `if/else`.
* 🔄 **Loop Handling** – Supports `while` and `until` style processes.
* 📊 **Automatic Flowchart Generation** – Converts extracted process structures into a visual flowchart.
* 🛡️ **Environment Variable Support** – API keys are stored securely using `.env`.

## How It Works

```text
Natural Language Input
        ↓
   NLP Processing
        ↓
    Gemini AI
        ↓
Structured Flowchart Data
        ↓
Flowchart Generator
        ↓
   Visual Flowchart
```

## Example

### Input

```text
A customer places an order. The system checks whether the item is available. If the item is available, the order is confirmed and payment is processed. Otherwise, the customer is notified that the item is unavailable.
```

### Output

The application identifies:

```text
Start
  ↓
Customer places an order
  ↓
Check item availability
  ↓
     ┌───────────────┐
     │ Item available?│
     └───────┬───────┘
        Yes  │  No
         ↓  │   ↓
 Order confirmed  Notify customer
         ↓
 Payment processed
```

## Tech Stack

* **Python**
* **Google Gemini API**
* **Google GenAI SDK**
* **Natural Language Processing**
* **Graphviz**
* **python-dotenv**
* **Regular Expressions**

## Project Structure

```text
nlp-flowchart-generator/
│
├── main.py
├── nlp_processor.py
├── flowchart_generator.py
├── flowchart.png
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/gomathikrishna5/nlp-flowchart-generator.git
cd nlp-flowchart-generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -U google-genai python-dotenv graphviz
```

### 4. Configure the Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**Do not upload the `.env` file to GitHub.**

### 5. Run the application

```bash
python main.py
```

Enter a process description when prompted.

## Security

The Gemini API key is loaded from an environment variable rather than being hardcoded in the source code.

The `.env` file is excluded from Git using `.gitignore`.

## Future Improvements

* Support for more complex nested conditions
* Improved NLP-based sentence classification
* Web-based user interface
* Interactive flowcharts
* Export flowcharts as PNG, SVG, and PDF
* Support for multiple flowchart styles
* Improved error handling and validation

## Author

**Gomathi Krishna**

B.Tech – Computer Science and Engineering (AI & ML)

## License

This project is intended for educational and portfolio purposes.
