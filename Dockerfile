FROM python:3.12-slim

WORKDIR /app

COPY requirements/ requirements/

RUN pip install --upgrade pip \
    && pip install -r requirements/dev.txt

COPY . .

EXPOSE 8000