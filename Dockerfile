FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY uptime-monitor.py .

CMD ["python", "-u", "uptime-monitor.py"]