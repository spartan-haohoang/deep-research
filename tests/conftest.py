"""Pytest configuration and fixtures."""

import os
import pytest
from unittest.mock import Mock, MagicMock, AsyncMock
from openai import OpenAI


# Set test environment variables
os.environ["OPENAI_API_KEY"] = "test-key-12345"
os.environ.setdefault("SENDGRID_API_KEY", "test-sendgrid-key")
os.environ.setdefault("SENDGRID_SENDER_EMAIL", "test@sender.com")
os.environ.setdefault("SENDGRID_RECIPIENT_EMAIL", "test@recipient.com")


@pytest.fixture
def mock_openai_client(monkeypatch):
    """Mock OpenAI client for testing."""
    mock_client = MagicMock(spec=OpenAI)
    mock_response = MagicMock()
    mock_response.choices = [MagicMock()]
    mock_response.choices[0].finish_reason = "stop"
    mock_response.choices[0].message = MagicMock()
    mock_response.choices[0].message.content = "Test response from AI"
    mock_response.choices[0].message.tool_calls = None

    mock_client.chat.completions.create.return_value = mock_response

    monkeypatch.setattr("openai.OpenAI", lambda **kwargs: mock_client)

    return mock_client


@pytest.fixture
def mock_agent_run_result():
    """Mock agent run result."""
    mock_result = MagicMock()
    mock_result.final_output = "Test output"
    return mock_result


@pytest.fixture
def sample_search_plan():
    """Sample search plan for testing."""
    from deep_research.planner_agent import WebSearchPlan, WebSearchItem

    return WebSearchPlan(
        searches=[
            WebSearchItem(reason="Test reason 1", query="test query 1"),
            WebSearchItem(reason="Test reason 2", query="test query 2"),
        ]
    )


@pytest.fixture
def sample_report_data():
    """Sample report data for testing."""
    from deep_research.writer_agent import ReportData

    return ReportData(
        short_summary="This is a test summary.",
        markdown_report="# Test Report\n\nThis is a test report.",
        follow_up_questions=["Question 1", "Question 2"],
    )
