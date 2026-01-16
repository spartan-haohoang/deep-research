"""Unit tests for the writer agent."""

import pytest
from deep_research.writer_agent import (
    create_writer_agent,
    ReportData,
    INSTRUCTIONS,
)


class TestWriterAgent:
    """Test cases for writer agent."""

    @pytest.mark.unit
    def test_create_writer_agent(self, mock_openai_client):
        """Test creating a writer agent."""
        agent = create_writer_agent(mock_openai_client)

        assert agent is not None
        assert agent.name == "WriterAgent"

    @pytest.mark.unit
    def test_report_data_model(self):
        """Test ReportData Pydantic model."""
        report = ReportData(
            short_summary="Test summary",
            markdown_report="# Test Report",
            follow_up_questions=["Q1", "Q2"],
        )

        assert report.short_summary == "Test summary"
        assert report.markdown_report == "# Test Report"
        assert len(report.follow_up_questions) == 2

    @pytest.mark.unit
    def test_report_data_empty_follow_ups(self):
        """Test ReportData with empty follow-up questions."""
        report = ReportData(
            short_summary="Test summary",
            markdown_report="# Test Report",
            follow_up_questions=[],
        )

        assert report.follow_up_questions == []

    @pytest.mark.unit
    def test_writer_agent_instructions(self):
        """Test that writer agent instructions are defined."""
        assert INSTRUCTIONS is not None
        assert isinstance(INSTRUCTIONS, str)
        assert len(INSTRUCTIONS) > 0
        assert "researcher" in INSTRUCTIONS.lower()
