FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

RUN addgroup --system bot && adduser --system --group bot
USER bot

CMD ["python", "src/bot/main.py"]