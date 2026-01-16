"""Planner Agent - Creates a search plan for research queries."""

from pydantic import BaseModel, Field
from openai import OpenAI
from agents import Agent


HOW_MANY_SEARCHES = 5

INSTRUCTIONS = f"""You are a helpful research assistant. Given a query, come up with a set of web searches \
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for."""


class WebSearchItem(BaseModel):
    """A single web search item with reason and query."""

    reason: str = Field(description="Your reasoning for why this search is important to the query.")
    query: str = Field(description="The search term to use for the web search.")


class WebSearchPlan(BaseModel):
    """A plan containing multiple web searches."""

    searches: list[WebSearchItem] = Field(
        description="A list of web searches to perform to best answer the query."
    )


def create_planner_agent(client: OpenAI) -> Agent:
    """Create and return a planner agent."""
    return Agent(
        name="PlannerAgent",
        instructions=INSTRUCTIONS,
        model="gpt-4o-mini",
        response_format=WebSearchPlan,
    )
