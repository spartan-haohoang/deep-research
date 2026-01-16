"""Search Agent - Performs web searches and summarizes results."""

from openai import OpenAI
from agents import Agent
from agents import WebSearchTool


INSTRUCTIONS = (
    "You are a research assistant. Given a search term, you search the web for that term and "
    "produce a concise summary of the results. The summary must be 2-3 paragraphs and less than 300 "
    "words. Capture the main points. Write succinctly, no need to have complete sentences or good "
    "grammar. This will be consumed by someone synthesizing a report, so it's vital you capture the "
    "essence and ignore any fluff. Do not include any additional commentary other than the summary itself."
)


def create_search_agent(client: OpenAI) -> Agent:
    """Create and return a search agent."""
    return Agent(
        name="Search agent",
        instructions=INSTRUCTIONS,
        tools=[WebSearchTool()],
        model="gpt-4o-mini",
    )
