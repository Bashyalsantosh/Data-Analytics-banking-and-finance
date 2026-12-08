
FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir \
    apache-airflow==2.10.5

CMD ["python", "--version"]
