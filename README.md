# AI Research Agent 🤖

An AI-powered research assistant built with **Python, LangChain, and Google Gemini**. Uses DuckDuckGo Search to retrieve information and generates structured research responses using Pydantic.

## Tech Stack
- Python
- LangChain
- Google Gemini
- DuckDuckGo Search
- Pydantic

## Installation
```bash
git clone https://github.com/YOUR_USERNAME/ai-agent.git
cd ai-agent

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file and add your Google API key:

```env
GOOGLE_API_KEY=your_api_key
```

## Run

```bash
python3 main.py
```

## Requirements

```txt
langchain
langchain-core
langchain-community
langchain-google-genai
python-dotenv
pydantic
wikipedia
duckduckgo-search
ddgs
```
