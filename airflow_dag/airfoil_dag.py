from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    'airfoil_noise_analysis',
    start_date=datetime(2025, 10, 1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    generate_data = BashOperator(
        task_id='generate_data',
        bash_command='python /full_path_to_project/data/synthetic_data.py'
    )

    send_to_kafka = BashOperator(
        task_id='send_to_kafka',
        bash_command='python /full_path_to_project/kafka/kafka_producer.py'
    )

    process_spark = BashOperator(
        task_id='process_spark',
        bash_command='spark-submit /full_path_to_project/spark/spark_consumer.py'
    )

    generate_data >> send_to_kafka >> process_spark