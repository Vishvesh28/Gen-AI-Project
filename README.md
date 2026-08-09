# Multi-Agent Research Assistant

A proof-of-concept research pipeline built with LangChain, Mistral AI, Tavily search, and Streamlit.

The project uses multiple agents to:
- search the web for recent information,
- scrape relevant content,
- generate a structured research report,
- critique the generated report.

## Features

- **Search Agent**: uses `tavily-python` to find recent, relevant URLs and summaries.
- **Reader Agent**: scrapes the selected URL content using BeautifulSoup.
- **Writer Agent**: generates a detailed research report with introduction, key findings, conclusion, and sources.
- **Critic Agent**: reviews the report and gives a score, strengths, and improvement suggestions.
- **Streamlit UI**: simple web interface in `app.py` that runs the full pipeline and shows results.

## Repository Structure

- `app.py` - Streamlit application entry point.
- `pipeline.py` - orchestrates the multi-step research pipeline.
- `agents.py` - defines the LLM and agent/chat chains.
- `tools.py` - search and scraping utility tools.
- `requirements.txt` - Python dependencies.
- `.env` - environment variables for API keys (not included in source control).

## Requirements

- Python 3.11+ recommended
- `pip` package manager
- A virtual environment is recommended to isolate dependencies

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create a `.env` file in the project root with your API keys:

```text
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Running the App

Launch the Streamlit interface:

```powershell
streamlit run app.py
```

Open the local URL shown in the terminal, enter a research topic, and click **Run Research Pipeline**.

## Usage

1. Type a research topic into the Streamlit input.
2. Click **Run Research Pipeline**.
3. Review the generated report, critic feedback, search results, and scraped content.
4. Download the final report as Markdown using the download button.

## Notes

- The app uses `ChatMistralAI` from `langchain_mistralai`.
- The search tool relies on the Tavily search API.
- Scraping is basic and extracts page text from the requested URL.
- The pipeline is designed as a demo and may require improved error handling for production use.

## License

This repository does not include a license file. Add one if you plan to share or distribute the project.
