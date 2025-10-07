FROM python:3.13

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY .env .
COPY src .

EXPOSE $API_PORT
CMD ["python", "main.py"]