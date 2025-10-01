from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from airflow.operators.bash_operator import BashOperator

# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2023, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Create the DAG
dag = DAG(
    'airfoil_noise_analysis',
    default_args=default_args,
    description='Airfoil noise analysis pipeline',
    schedule_interval=timedelta(days=1),
    catchup=False,
)

# Define tasks
generate_data = BashOperator(
    task_id='generate_data',
    bash_command='python /app/data/synthetic_data.py',
    dag=dag,
)

send_to_kafka = BashOperator(
    task_id='send_to_kafka',
    bash_command='python /app/kafka/kafka_producer.py',
    dag=dag,
)

process_spark = BashOperator(
    task_id='process_spark',
    bash_command='spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 /app/spark/spark_consumer.py',
    dag=dag,
)

visualize = BashOperator(
    task_id='visualize',
    bash_command='python /app/visualize/visualize.py',
    dag=dag,
)

# Set task dependencies
generate_data >> send_to_kafka >> process_spark >> visualize
