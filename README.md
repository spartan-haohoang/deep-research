# 🔍 Deep Research Agent

A production-ready multi-agent research system that uses AI agents to conduct comprehensive research on any topic. This application orchestrates multiple specialized agents to plan searches, gather information, synthesize reports, and optionally send results via email.

## ✨ Features

- **Multi-Agent Architecture**: Four specialized agents working together:
  - **Planner Agent**: Creates strategic search plans for research queries
  - **Search Agent**: Performs web searches and summarizes results
  - **Writer Agent**: Synthesizes research into comprehensive reports
  - **Email Agent**: Sends formatted research reports via email (optional)
- **Streamlit UI**: Beautiful, modern web interface for easy interaction
- **Docker Support**: Fully containerized for easy deployment
- **Environment-based Configuration**: Secure API key management
- **Production Ready**: Includes health checks, error handling, and best practices
- **Test Coverage**: Comprehensive TDD tests with pytest

## 📋 Prerequisites

- Python 3.12 or higher
- [uv](https://github.com/astral-sh/uv) package manager (recommended) or pip
- Docker and Docker Compose (for containerized deployment)
- OpenAI API key ([get one here](https://platform.openai.com/api-keys))
- Optional: SendGrid API key for email functionality ([sign up here](https://sendgrid.com/))

## 🚀 Quick Start

### Option 1: Using Docker (Recommended)

1. **Clone or navigate to the project directory:**
   ```bash
   cd deep-research
   ```

2. **Create environment file:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   # Optionally add SENDGRID_API_KEY if you want email functionality
   ```

3. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

4. **Access the application:**
   - Open your browser to `http://localhost:8501`

### Option 2: Local Development

1. **Install uv (if not already installed):**
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **Navigate to project directory:**
   ```bash
   cd deep-research
   ```

3. **Create and activate virtual environment:**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```bash
   uv sync
   ```

5. **Create environment file:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

6. **Run the application:**
   ```bash
   uv run streamlit run src/deep_research/app.py
   ```

7. **Access the application:**
   - Open your browser to `http://localhost:8501`

## 📁 Project Structure

```
deep-research/
├── src/
│   └── deep_research/
│       ├── __init__.py
│       ├── app.py              # Streamlit UI application
│       ├── research_manager.py  # Orchestrates the research workflow
│       ├── planner_agent.py     # Creates search plans
│       ├── search_agent.py      # Performs web searches
│       ├── writer_agent.py      # Writes comprehensive reports
│       └── email_agent.py       # Sends reports via email
├── tests/                       # Test suite
│   ├── __init__.py
│   ├── conftest.py             # Pytest fixtures
│   ├── test_planner_agent.py
│   ├── test_search_agent.py
│   ├── test_writer_agent.py
│   ├── test_email_agent.py
│   └── test_research_manager.py
├── scripts/                     # Utility scripts (optional)
├── Dockerfile                   # Docker image definition
├── docker-compose.yml           # Docker Compose configuration
├── pyproject.toml               # Python project configuration (uv)
├── pytest.ini                   # Pytest configuration
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
├── Makefile                     # Convenience commands
└── README.md                    # This file
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root with the following variables:

```bash
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional - for email functionality
SENDGRID_API_KEY=your_sendgrid_api_key_here
SENDGRID_SENDER_EMAIL=your_verified_sender_email@example.com
SENDGRID_RECIPIENT_EMAIL=recipient@example.com

# Streamlit Configuration
STREAMLIT_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
STREAMLIT_SERVER_HEADLESS=true
STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
```

### SendGrid Setup (Optional)

If you want to use the email functionality:

1. Sign up for a [SendGrid account](https://sendgrid.com/)
2. Create an API key in the SendGrid dashboard
3. Verify a sender email address (single sender or domain)
4. Add the credentials to your `.env` file

## 🐳 Docker Commands

### Build the image:
```bash
docker-compose build
# or
make docker-build
```

### Run the container:
```bash
docker-compose up
# or
make docker-up
```

### Run in detached mode:
```bash
docker-compose up -d
```

### View logs:
```bash
docker-compose logs -f
# or
make docker-logs
```

### Stop the container:
```bash
docker-compose down
# or
make docker-down
```

### Rebuild after code changes:
```bash
docker-compose up --build
```

## 🛠️ Development

### Using uv (Recommended)

```bash
# Install dependencies
uv sync

# Run the app
uv run streamlit run src/deep_research/app.py
# or
make run

# Run with dev dependencies
uv sync --dev

# Run tests
uv run pytest
# or
make test

# Run tests with coverage
uv run pytest --cov=src/deep_research --cov-report=html
# or
make test-cov

# Format code
uv run black src/

# Lint code
uv run ruff check src/
```

### Using pip (Alternative)

```bash
# Install dependencies
pip install -e .

# Run the app
streamlit run src/deep_research/app.py

# Run tests
pytest
```

### Using Makefile Commands

```bash
make help          # Show all available commands
make setup         # Create .env from .env.example
make install       # Install dependencies
make run           # Run the application locally
make test          # Run tests
make test-cov      # Run tests with coverage
make docker-build  # Build Docker image
make docker-up     # Start Docker container
make docker-down   # Stop Docker container
make docker-logs   # View Docker logs
make clean         # Clean Python cache and build files
```

## 📝 How It Works

The Deep Research Agent uses a multi-agent workflow:

1. **User Query**: User enters a research topic in the Streamlit UI
2. **Planning Phase**: The Planner Agent analyzes the query and creates a strategic search plan (5 searches by default)
3. **Search Phase**: The Search Agent performs parallel web searches for each planned query and summarizes results
4. **Writing Phase**: The Writer Agent synthesizes all search results into a comprehensive markdown report (5-10 pages, 1000+ words)
5. **Email Phase** (Optional): The Email Agent formats and sends the report via SendGrid

### Agent Details

- **Planner Agent**: Uses `gpt-4o-mini` to create structured search plans
- **Search Agent**: Uses `gpt-4o-mini` with web search tools to gather and summarize information
- **Writer Agent**: Uses `gpt-4o-mini` to synthesize research into detailed reports
- **Email Agent**: Uses `gpt-4o-mini` to format reports as HTML emails

## 🧪 Testing

The project includes comprehensive test coverage:

```bash
# Run all tests
pytest

# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Run with coverage report
pytest --cov=src/deep_research --cov-report=html
```

Test structure:
- **Unit tests**: Test individual agents and components in isolation
- **Integration tests**: Test the full research workflow
- **Fixtures**: Shared test data and mocks in `conftest.py`

## 🔒 Security Best Practices

- Never commit your `.env` file to version control
- Keep your OpenAI API key secure and rotate it regularly
- Use environment variables for all sensitive data
- Review the `.gitignore` file to ensure sensitive files are excluded
- For SendGrid, use verified sender addresses and keep API keys secure

## 🐛 Troubleshooting

### Issue: "OPENAI_API_KEY not set"
**Solution**: Make sure you've created a `.env` file with your API key:
```bash
cp .env.example .env
# Edit .env and add your key
```

### Issue: "ModuleNotFoundError: No module named 'openai_agents'"
**Solution**: Make sure dependencies are installed:
```bash
uv sync
# or
pip install -e .
```

### Issue: Docker build fails
**Solution**: 
- Make sure Docker is running
- Check that you have enough disk space
- Try rebuilding: `docker-compose build --no-cache`

### Issue: Port already in use
**Solution**: Change the port in `docker-compose.yml` or `.env`:
```yaml
ports:
  - "8502:8501"  # Use port 8502 instead
```

### Issue: Email sending fails
**Solution**:
- Verify your SendGrid API key is correct
- Ensure your sender email is verified in SendGrid
- Check that recipient email is valid
- Review SendGrid dashboard for delivery status

### Issue: Web searches not working
**Solution**:
- Check your OpenAI API key is valid and has credits
- Verify internet connectivity
- Check OpenAI API status

## 📚 API Costs

This application uses OpenAI's API, which incurs costs based on usage:
- **gpt-4o-mini**: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens

A typical research query might use:
- Planner: ~500 tokens
- 5 searches: ~2,500 tokens each = 12,500 tokens
- Writer: ~5,000 tokens (input) + ~3,000 tokens (output) = 8,000 tokens
- Email: ~1,000 tokens
- **Total**: ~22,000 tokens ≈ $0.01-0.02 per research query

Monitor your usage at [OpenAI's usage dashboard](https://platform.openai.com/usage).

## 🚀 Deployment

### Production Deployment

1. Set up environment variables on your hosting platform
2. Build and push Docker image to your registry
3. Deploy using Docker Compose or Kubernetes
4. Set up monitoring and logging
5. Configure health checks

### Environment-Specific Configuration

- **Development**: Use `.env` file with local settings
- **Production**: Use environment variables or secrets management
- **Docker**: Use `docker-compose.yml` for local development
- **Cloud**: Use platform-specific configuration (e.g., AWS Secrets Manager)

## 🤝 Contributing

This is a project from "The Complete Agent & MCP Course", but suggestions and improvements are welcome!

## 📄 License

This project is part of "The Complete Agent & MCP Course" educational content.

## 🙏 Acknowledgments

- Built as part of Project 3 from "The Complete Agent & MCP Course"
- Uses OpenAI's API and Agents SDK for AI capabilities
- Streamlit for the web interface
- uv for fast Python package management
- SendGrid for email delivery

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the course materials
3. Check OpenAI's API documentation
4. Review SendGrid's documentation for email issues

---

**Happy researching! 🔍**
