# Multi-Agent Research System

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

A research assistant that searches the web, reads a relevant source, drafts a structured report, and asks a critic chain to review it. Use the Streamlit interface to submit a research question and inspect or download the results.

## Features

- Search the web with Tavily.
- Select and scrape a relevant page, with multiple content-extraction strategies.
- Generate a structured report from the collected research.
- Review the report with a critic chain.
- View search results, extracted source text, and critic feedback in the UI.
- Download the report as a Markdown file.

## Technology

- Python 3.11
- Streamlit
- LangChain agents and LCEL, with LangGraph agent execution
- OpenAI chat models through `langchain-openai`
- Tavily Search API
- Requests, Beautiful Soup, Readability, and Trafilatura for page retrieval and extraction

## Requirements

- Python 3.11
- An OpenAI API key with access to the configured chat model
- A Tavily API key

The model is currently configured in `src/agents/agents.py` as `gpt-6-astra`. Change the `ChatOpenAI` model value there to a model available to your OpenAI API project if needed.

## Installation

Clone the repository and enter its directory:

```bash
git clone https://github.com/sanjayMamidipaka/LangChain-MultiAgent-Research-System.git
cd LangChain-MultiAgent-Research-System
```

Create and activate a Conda environment, then install the dependencies:

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
python -m pip install -r requirements.txt
```

Alternatively, create a Python 3.11 virtual environment and install the same requirements:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your-openai-api-key
TAVILY_API_KEY=your-tavily-api-key
```

Keep `.env` private. It is ignored by Git; do not commit API keys or paste them into issues and pull requests.

## Run

Start the Streamlit app from the project root with the environment activated:

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, enter a research question, and select **Run research**. The app displays progress through search, reading, report drafting, and review. The report, evidence, and critic feedback are available in separate tabs.

## Architecture

```mermaid
flowchart LR
	User[Research question] --> UI[Streamlit app]
	UI --> Pipeline[Research pipeline]
	Pipeline --> Search[Search agent]
	Search --> Tavily[Tavily search tool]
	Search --> Reader[Reader agent]
	Reader --> Scraper[URL scraping and extraction]
	Tavily --> Results[Search results]
	Scraper --> Source[Extracted source text]
	Results --> Reader
	Pipeline --> Writer[Writer LCEL chain]
	Pipeline --> Critic[Critic LCEL chain]
	Results --> Writer
	Source --> Writer
	Writer --> Critic
	Critic --> UI
	Writer --> UI
	Results --> UI
	Source --> UI
```

The search and reader agents can call their assigned tools. The writer and critic are fixed prompt-model-parser LCEL chains. `run_research_pipeline()` coordinates these stages and returns search results, scraped content, the report, and critic feedback to the UI.

## Contributing

Bug reports, documentation improvements, and pull requests are welcome. For changes, describe the problem or use case, keep changes focused, and include relevant verification steps.

## License

This project is distributed under the Apache License 2.0. See [LICENSE](LICENSE) for details.
