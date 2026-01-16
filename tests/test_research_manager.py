"""Unit tests for the research manager."""

import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from deep_research.research_manager import ResearchManager


class TestResearchManager:
    """Test cases for research manager."""

    @pytest.mark.unit
    def test_initialization_with_default_client(self):
        """Test research manager initialization with default client."""
        manager = ResearchManager()

        assert manager.client is not None
        assert manager.planner_agent is not None
        assert manager.search_agent is not None
        assert manager.writer_agent is not None
        assert manager.email_agent is not None

    @pytest.mark.unit
    def test_initialization_with_custom_client(self, mock_openai_client):
        """Test research manager initialization with custom client."""
        manager = ResearchManager(client=mock_openai_client)

        assert manager.client == mock_openai_client

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_plan_searches(self, mock_openai_client, sample_search_plan):
        """Test planning searches."""
        manager = ResearchManager(client=mock_openai_client)

        with patch("deep_research.research_manager.Runner.run") as mock_run:
            mock_result = MagicMock()
            mock_result.final_output = sample_search_plan
            mock_run.return_value = mock_result

            result = await manager.plan_searches("test query")

            assert isinstance(result, type(sample_search_plan))
            assert len(result.searches) == 2
            mock_run.assert_called_once()

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_perform_searches(self, mock_openai_client, sample_search_plan):
        """Test performing searches."""
        manager = ResearchManager(client=mock_openai_client)

        with patch.object(manager, "search", new_callable=AsyncMock) as mock_search:
            mock_search.return_value = "Search result"

            results = await manager.perform_searches(sample_search_plan)

            assert len(results) == 2
            assert mock_search.call_count == 2

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_search_success(self, mock_openai_client):
        """Test successful search."""
        manager = ResearchManager(client=mock_openai_client)
        from deep_research.planner_agent import WebSearchItem

        item = WebSearchItem(reason="Test reason", query="test query")

        with patch("deep_research.research_manager.Runner.run") as mock_run:
            mock_result = MagicMock()
            mock_result.final_output = "Search result text"
            mock_run.return_value = mock_result

            result = await manager.search(item)

            assert result == "Search result text"
            mock_run.assert_called_once()

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_search_failure(self, mock_openai_client):
        """Test search failure handling."""
        manager = ResearchManager(client=mock_openai_client)
        from deep_research.planner_agent import WebSearchItem

        item = WebSearchItem(reason="Test reason", query="test query")

        with patch("deep_research.research_manager.Runner.run") as mock_run:
            mock_run.side_effect = Exception("Search failed")

            result = await manager.search(item)

            assert result is None

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_write_report(self, mock_openai_client, sample_report_data):
        """Test writing report."""
        manager = ResearchManager(client=mock_openai_client)

        with patch("deep_research.research_manager.Runner.run") as mock_run:
            mock_result = MagicMock()
            mock_result.final_output = sample_report_data
            mock_run.return_value = mock_result

            result = await manager.write_report("test query", ["result1", "result2"])

            assert isinstance(result, type(sample_report_data))
            assert result.markdown_report == sample_report_data.markdown_report
            mock_run.assert_called_once()

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_send_email(self, mock_openai_client, sample_report_data):
        """Test sending email."""
        manager = ResearchManager(client=mock_openai_client)

        with patch("deep_research.research_manager.Runner.run") as mock_run:
            mock_result = MagicMock()
            mock_run.return_value = mock_result

            result = await manager.send_email(sample_report_data)

            assert result == mock_result
            mock_run.assert_called_once()

    @pytest.mark.integration
    @pytest.mark.asyncio
    @pytest.mark.slow
    async def test_run_full_workflow_no_email(self, mock_openai_client, sample_search_plan, sample_report_data):
        """Test full research workflow without email."""
        manager = ResearchManager(client=mock_openai_client)

        with patch("deep_research.research_manager.Runner.run") as mock_run:
            # Mock plan_searches
            mock_plan_result = MagicMock()
            mock_plan_result.final_output = sample_search_plan
            # Mock search
            mock_search_result = MagicMock()
            mock_search_result.final_output = "Search result"
            # Mock write_report
            mock_write_result = MagicMock()
            mock_write_result.final_output = sample_report_data

            mock_run.side_effect = [mock_plan_result, mock_search_result, mock_search_result, mock_write_result]

            chunks = []
            async for chunk in manager.run("test query", send_email=False):
                chunks.append(chunk)

            assert len(chunks) > 0
            assert "Starting research" in chunks[0]
            assert sample_report_data.markdown_report in chunks[-1]
