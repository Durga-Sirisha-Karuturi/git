FROM python:3.11-slim

WORKDIR /app
COPY app.py .

RUN pip install flask elastic-apm

CMD ["python", "app.py"]

