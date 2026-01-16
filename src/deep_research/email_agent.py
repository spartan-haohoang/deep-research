"""Email Agent - Sends research reports via email using SendGrid."""

import os
from typing import Dict, Optional

import sendgrid
from openai import OpenAI
from agents import Agent
from agents import function_tool
from sendgrid.helpers.mail import Content, Email, Mail, To


def send_email(subject: str, html_body: str, recipient_email: Optional[str] = None) -> Dict[str, str]:
    """Send an email with the given subject and HTML body."""
    api_key = os.environ.get("SENDGRID_API_KEY")
    if not api_key:
        raise ValueError("SENDGRID_API_KEY environment variable is not set")

    sender_email = os.environ.get("SENDGRID_SENDER_EMAIL")
    if not sender_email:
        raise ValueError("SENDGRID_SENDER_EMAIL environment variable is not set")

    recipient = recipient_email or os.environ.get("SENDGRID_RECIPIENT_EMAIL")
    if not recipient:
        raise ValueError(
            "SENDGRID_RECIPIENT_EMAIL environment variable is not set and no recipient provided"
        )

    sg = sendgrid.SendGridAPIClient(api_key=api_key)
    from_email = Email(sender_email)
    to_email = To(recipient)
    content = Content("text/html", html_body)
    mail = Mail(from_email, to_email, subject, content).get()
    response = sg.client.mail.send.post(request_body=mail)
    print(f"Email response: {response.status_code}")
    return {"status": "success", "status_code": str(response.status_code)}


INSTRUCTIONS = """You are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report. You should use your tool to send one email, providing the 
report converted into clean, well presented HTML with an appropriate subject line."""


def create_email_agent(client: OpenAI) -> Agent:
    """Create and return an email agent."""
    email_tool = function_tool(send_email)

    return Agent(
        name="Email agent",
        instructions=INSTRUCTIONS,
        tools=[email_tool],
        model="gpt-4o-mini",
    )
