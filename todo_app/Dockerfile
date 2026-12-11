FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt main.py ./
RUN pip install -r requirements.txt
VOLUME ["/app/data"]
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
