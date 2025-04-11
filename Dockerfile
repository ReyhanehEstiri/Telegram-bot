FROM python:3.13.0

WORKDIR /app

COPY .env .
COPY app.py .
COPY src /app/src
COPY requirements.txt .
COPY appsettings.json .

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

CMD ["python", "./app.py"]
