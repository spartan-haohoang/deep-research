"""Unit tests for the search agent."""

import pytest
from deep_research.search_agent import create_search_agent, INSTRUCTIONS


class TestSearchAgent:
    """Test cases for search agent."""

    @pytest.mark.unit
    def test_create_search_agent(self, mock_openai_client):
        """Test creating a search agent."""
        agent = create_search_agent(mock_openai_client)

        assert agent is not None
        assert agent.name == "Search agent"

    @pytest.mark.unit
    def test_search_agent_instructions(self):
        """Test that search agent instructions are defined."""
        assert INSTRUCTIONS is not None
        assert isinstance(INSTRUCTIONS, str)
        assert len(INSTRUCTIONS) > 0
        assert "research assistant" in INSTRUCTIONS.lower()
