"""Unit tests for the planner agent."""

import pytest
from unittest.mock import Mock, patch
from deep_research.planner_agent import (
    create_planner_agent,
    WebSearchPlan,
    WebSearchItem,
    HOW_MANY_SEARCHES,
)


class TestPlannerAgent:
    """Test cases for planner agent."""

    @pytest.mark.unit
    def test_create_planner_agent(self, mock_openai_client):
        """Test creating a planner agent."""
        agent = create_planner_agent(mock_openai_client)

        assert agent is not None
        assert agent.name == "PlannerAgent"

    @pytest.mark.unit
    def test_web_search_item_model(self):
        """Test WebSearchItem Pydantic model."""
        item = WebSearchItem(reason="Test reason", query="test query")

        assert item.reason == "Test reason"
        assert item.query == "test query"

    @pytest.mark.unit
    def test_web_search_plan_model(self):
        """Test WebSearchPlan Pydantic model."""
        items = [
            WebSearchItem(reason="Reason 1", query="Query 1"),
            WebSearchItem(reason="Reason 2", query="Query 2"),
        ]
        plan = WebSearchPlan(searches=items)

        assert len(plan.searches) == 2
        assert plan.searches[0].query == "Query 1"
        assert plan.searches[1].query == "Query 2"

    @pytest.mark.unit
    def test_how_many_searches_constant(self):
        """Test that HOW_MANY_SEARCHES is set correctly."""
        assert HOW_MANY_SEARCHES == 5
        assert isinstance(HOW_MANY_SEARCHES, int)
        assert HOW_MANY_SEARCHES > 0
