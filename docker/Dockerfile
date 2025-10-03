FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY scripts/ /app/scripts
COPY configs/ /app/configs

# Default command runs static analysis (override for other steps)
CMD ["python", "scripts/static_analysis.py"]
