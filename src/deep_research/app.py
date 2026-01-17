"""Streamlit application for Deep Research Agent."""

import asyncio
import os
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from deep_research.research_manager import ResearchManager

# Load environment variables
load_dotenv(override=True)

# Page configuration
st.set_page_config(
    page_title="Deep Research Agent",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .status-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        margin: 0.5rem 0;
    }
    .report-container {
        padding: 1.5rem;
        border-radius: 0.5rem;
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def check_environment():
    """Check if required environment variables are set."""
    missing = []
    if not os.getenv("OPENAI_API_KEY"):
        missing.append("OPENAI_API_KEY")
    return missing


def main():
    """Main Streamlit application."""
    st.markdown('<div class="main-header">🔍 Deep Research Agent</div>', unsafe_allow_html=True)

    # Sidebar configuration
    with st.sidebar:
        st.header("Configuration")
        send_email = st.checkbox("Send email report", value=False)
        if send_email:
            st.info("Email will be sent using SendGrid configuration from .env file")

        st.header("Environment Check")
        missing_vars = check_environment()
        if missing_vars:
            st.error(f"Missing environment variables: {', '.join(missing_vars)}")
            st.info("Please set these in your .env file or environment")
        else:
            st.success("All required environment variables are set")

        st.header("About")
        st.markdown(
            """
            This Deep Research Agent uses multiple AI agents to:
            1. **Plan** research searches
            2. **Search** the web for information
            3. **Write** a comprehensive report
            4. **Email** the report (optional)
            """
        )

    # Main content area
    st.markdown("### Enter your research query")
    query = st.text_input(
        "Research Topic",
        placeholder="e.g., 'Latest developments in AI agent frameworks in 2025'",
        label_visibility="collapsed",
    )

    col1, col2 = st.columns([1, 4])
    with col1:
        run_button = st.button("🔍 Start Research", type="primary", use_container_width=True)

    if run_button and query:
        if missing_vars:
            st.error("Please configure your environment variables before running research.")
        else:
            # Initialize session state for status and report
            if "status" not in st.session_state:
                st.session_state.status = []
            if "report" not in st.session_state:
                st.session_state.report = ""

            # Create status placeholder
            status_placeholder = st.empty()
            report_placeholder = st.empty()

            # Run research
            try:
                manager = ResearchManager()
                status_messages = []

                # Create async function to run research
                async def run_research():
                    async for chunk in manager.run(query, send_email=send_email):
                        status_messages.append(chunk)
                        # Update status display
                        with status_placeholder.container():
                            st.markdown("### Status")
                            for msg in status_messages:
                                st.markdown(f'<div class="status-box">{msg}</div>', unsafe_allow_html=True)

                # Run the async function
                asyncio.run(run_research())

                # Display final report
                if status_messages:
                    final_report = status_messages[-1]
                    st.session_state.report = final_report

                    with report_placeholder.container():
                        st.markdown("### Research Report")
                        st.markdown('<div class="report-container">', unsafe_allow_html=True)
                        st.markdown(final_report)
                        st.markdown("</div>", unsafe_allow_html=True)

                        # Download button
                        st.download_button(
                            label="📥 Download Report",
                            data=final_report,
                            file_name="research_report.md",
                            mime="text/markdown",
                        )

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.exception(e)

    elif run_button and not query:
        st.warning("Please enter a research query.")

    # Display previous report if available
    if "report" in st.session_state and st.session_state.report:
        st.markdown("---")
        st.markdown("### Previous Report")
        st.markdown(st.session_state.report)


if __name__ == "__main__":
    main()
