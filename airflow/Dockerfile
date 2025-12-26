FROM apache/airflow:2.7.0-python3.11

USER root

RUN apt-get update && \
    apt-get install -y gcc python3-dev && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

USER airflow

RUN pip install --no-cache-dir \
    psycopg2-binary==2.9.9 \
    kafka-python==2.0.2 \
    sqlalchemy==1.4.48 \
    apache-airflow-providers-postgres==5.10.0

ENV PYTHONUNBUFFERED=1
ENV AIRFLOW_HOME=/opt/airflow

EXPOSE 8080

CMD ["webserver"]
