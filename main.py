from src.tools.tools import web_search, scrape_url
from src.pipelines.pipeline import run_research_pipeline

# r = web_search.invoke("What is latest ai research?")
# print(r)

topic = "The impact of ai on job market in 2026"
run_research_pipeline(topic)