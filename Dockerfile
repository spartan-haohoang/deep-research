# Use Python 3.12 slim image
FROM python:3.12-slim

# Install curl for health checks
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Install uv for fast Python package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set environment variables
ENV UV_SYSTEM_PYTHON=1 \
    UV_NO_CACHE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app/src

# Copy project files needed for installation
COPY pyproject.toml ./
COPY README.md ./

# Install dependencies using uv
# Use uv pip install for better Docker compatibility
# Note: Installing all dependencies (dev deps excluded by default in production)
RUN uv pip install --system --no-cache-dir -e .

# Copy application code
COPY src/ ./src/

# Expose Streamlit port
EXPOSE 8501

# Health check (using curl which is available in slim image)
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Run Streamlit app using Python directly (dependencies installed system-wide)
CMD ["python", "-m", "streamlit", "run", "src/deep_research/app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]
