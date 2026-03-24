# AI Research Agent

An autonomous AI research agent that takes a topic as input, searches the web, summarizes the findings, and generates a structured research report.

## Features

- Automatic web research using DuckDuckGo
- AI-powered summarization using Groq LLM
- Structured report generation
- Simple Streamlit web interface

## Project Structure

```
ai_research_agent/
├── agents/
│   ├── planner_agent.py      # Breaks topic into subtasks
│   ├── research_agent.py     # Searches web for each subtask
│   ├── summarizer_agent.py   # Summarizes research data
│   └── writer_agent.py       # Writes final report
├── tools/
│   └── search_tool.py        # DuckDuckGo search tool
├── app.py                    # Streamlit web app
├── main.py                   # Main agent pipeline
├── requirements.txt          # Project dependencies
└── .env                      # API keys (not pushed to GitHub)
```

## How It Works

```
User Input → Planner → Research → Summarize → Write Report → Display
```

1. **Planner** - Breaks the topic into 5 subtasks
2. **Research** - Searches DuckDuckGo for each subtask in parallel
3. **Summarizer** - Summarizes all research data using Groq LLM
4. **Writer** - Generates a structured report with Title, Introduction, Applications, Benefits, Challenges, Future, and Conclusion

## Tech Stack

- Python 3.12
- [LangChain](https://langchain.com/)
- [Groq LLM](https://console.groq.com/) (llama-3.3-70b-versatile)
- [DuckDuckGo Search](https://pypi.org/project/ddgs/)
- [Streamlit](https://streamlit.io/)

## Setup

**1. Clone the repository**
```bash
git clone https://github.com/<your-username>/ai_research_agent.git
cd ai_research_agent
```

**2. Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Create `.env` file**
```
GROQ_API_KEY=your_groq_api_key_here
```

Get your free Groq API key at: https://console.groq.com/keys

**5. Run the app**
```bash
streamlit run app.py
```

## Usage

1. Enter a research topic (e.g. `Artificial Intelligence`)
2. Click **Generate Report**
3. Wait for the AI to research and generate the report

## Environment Variables

| Variable | Description |
|----------|-------------|
| `GROQ_API_KEY` | Your Groq API key |

## License

MIT License
# ai_research_agent
# ai_research_agent
