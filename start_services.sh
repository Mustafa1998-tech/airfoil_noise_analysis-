#!/bin/bash

# Wait for Kafka to be ready
echo "Waiting for Kafka to be ready..."
cub kafka-ready -b kafka:29092 1 60

# Create Kafka topic
echo "Creating Kafka topic..."
kafka-topics --bootstrap-server kafka:29092 --create --topic airfoil_noise --partitions 1 --replication-factor 1 --if-not-exists

# Start the Spark application
echo "Starting Spark application..."
spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 /app/spark/spark_consumer.py &

# Keep the container running
sleep infinity
