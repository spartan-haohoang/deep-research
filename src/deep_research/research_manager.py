"""Research Manager - Orchestrates the deep research workflow."""

import asyncio
from typing import AsyncIterator, Optional

from openai import OpenAI
from agents import Agent, Runner

from .email_agent import create_email_agent
from .planner_agent import WebSearchItem, WebSearchPlan, create_planner_agent
from .search_agent import create_search_agent
from .writer_agent import ReportData, create_writer_agent


class ResearchManager:
    """Manages the deep research workflow."""

    def __init__(self, client: Optional[OpenAI] = None):
        """Initialize the research manager with OpenAI client."""
        self.client = client or OpenAI()
        self.planner_agent = create_planner_agent(self.client)
        self.search_agent = create_search_agent(self.client)
        self.writer_agent = create_writer_agent(self.client)
        self.email_agent = create_email_agent(self.client)

    async def run(self, query: str, send_email: bool = False) -> AsyncIterator[str]:
        """Run the deep research process, yielding status updates and the final report."""
        yield "Starting research..."
        search_plan = await self.plan_searches(query)
        yield f"Searches planned ({len(search_plan.searches)} searches), starting to search..."
        search_results = await self.perform_searches(search_plan)
        yield f"Searches complete ({len(search_results)} results), writing report..."
        report = await self.write_report(query, search_results)
        yield "Report written"

        if send_email:
            yield "Sending email..."
            try:
                await self.send_email(report)
                yield "Email sent successfully"
            except Exception as e:
                yield f"Email failed: {str(e)}"

        yield report.markdown_report

    async def plan_searches(self, query: str) -> WebSearchPlan:
        """Plan the searches to perform for the query."""
        print("Planning searches...")
        result = await Runner.run(
            self.planner_agent,
            f"Query: {query}",
        )
        plan = result.final_output
        if isinstance(plan, WebSearchPlan):
            print(f"Will perform {len(plan.searches)} searches")
            return plan
        raise ValueError("Unexpected output format from planner agent")

    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        """Perform the searches for the query."""
        print("Searching...")
        num_completed = 0
        tasks = [asyncio.create_task(self.search(item)) for item in search_plan.searches]
        results = []
        for task in asyncio.as_completed(tasks):
            result = await task
            if result is not None:
                results.append(result)
            num_completed += 1
            print(f"Searching... {num_completed}/{len(tasks)} completed")
        print("Finished searching")
        return results

    async def search(self, item: WebSearchItem) -> str | None:
        """Perform a search for the query."""
        input_text = f"Search term: {item.query}\nReason for searching: {item.reason}"
        try:
            result = await Runner.run(
                self.search_agent,
                input_text,
            )
            return str(result.final_output)
        except Exception as e:
            print(f"Search failed for {item.query}: {e}")
            return None

    async def write_report(self, query: str, search_results: list[str]) -> ReportData:
        """Write the report for the query."""
        print("Thinking about report...")
        input_text = f"Original query: {query}\nSummarized search results: {search_results}"
        result = await Runner.run(
            self.writer_agent,
            input_text,
        )

        report = result.final_output
        if isinstance(report, ReportData):
            print("Finished writing report")
            return report
        raise ValueError("Unexpected output format from writer agent")

    async def send_email(self, report: ReportData) -> None:
        """Send the report via email."""
        print("Writing email...")
        result = await Runner.run(
            self.email_agent,
            report.markdown_report,
        )
        print("Email sent")
        return result
