"""Unit tests for the email agent."""

import os
import pytest
from unittest.mock import patch, MagicMock
from deep_research.email_agent import create_email_agent, send_email


class TestEmailAgent:
    """Test cases for email agent."""

    @pytest.mark.unit
    def test_create_email_agent(self, mock_openai_client):
        """Test creating an email agent."""
        agent = create_email_agent(mock_openai_client)

        assert agent is not None
        assert agent.name == "Email agent"

    @pytest.mark.unit
    @patch("deep_research.email_agent.sendgrid.SendGridAPIClient")
    def test_send_email_success(self, mock_sendgrid_class):
        """Test sending email successfully."""
        # Setup mocks
        mock_sg = MagicMock()
        mock_sendgrid_class.return_value = mock_sg
        mock_response = MagicMock()
        mock_response.status_code = 202
        mock_sg.client.mail.send.post.return_value = mock_response

        # Set environment variables
        os.environ["SENDGRID_API_KEY"] = "test-key"
        os.environ["SENDGRID_SENDER_EMAIL"] = "sender@test.com"
        os.environ["SENDGRID_RECIPIENT_EMAIL"] = "recipient@test.com"

        result = send_email("Test Subject", "<html>Test Body</html>")

        assert result["status"] == "success"
        assert result["status_code"] == "202"
        mock_sg.client.mail.send.post.assert_called_once()

    @pytest.mark.unit
    def test_send_email_missing_api_key(self):
        """Test sending email with missing API key."""
        if "SENDGRID_API_KEY" in os.environ:
            del os.environ["SENDGRID_API_KEY"]

        with pytest.raises(ValueError, match="SENDGRID_API_KEY"):
            send_email("Test Subject", "<html>Test Body</html>")

    @pytest.mark.unit
    def test_send_email_missing_sender(self):
        """Test sending email with missing sender email."""
        os.environ["SENDGRID_API_KEY"] = "test-key"
        if "SENDGRID_SENDER_EMAIL" in os.environ:
            del os.environ["SENDGRID_SENDER_EMAIL"]

        with pytest.raises(ValueError, match="SENDGRID_SENDER_EMAIL"):
            send_email("Test Subject", "<html>Test Body</html>")

    @pytest.mark.unit
    def test_send_email_with_recipient_parameter(self):
        """Test sending email with recipient parameter."""
        os.environ["SENDGRID_API_KEY"] = "test-key"
        os.environ["SENDGRID_SENDER_EMAIL"] = "sender@test.com"
        if "SENDGRID_RECIPIENT_EMAIL" in os.environ:
            del os.environ["SENDGRID_RECIPIENT_EMAIL"]

        with patch("deep_research.email_agent.sendgrid.SendGridAPIClient") as mock_sg_class:
            mock_sg = MagicMock()
            mock_sg_class.return_value = mock_sg
            mock_response = MagicMock()
            mock_response.status_code = 202
            mock_sg.client.mail.send.post.return_value = mock_response

            result = send_email("Test Subject", "<html>Test Body</html>", recipient_email="custom@test.com")

            assert result["status"] == "success"
