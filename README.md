# Airfoil Noise Analysis Pipeline

A real-time data processing pipeline for analyzing airfoil noise characteristics using Apache Kafka, Spark, and Airflow, all containerized with Docker for easy setup and deployment.

## Project Overview

This project implements a complete data pipeline for airfoil noise analysis with the following features:
- 🚀 **Containerized** environment with Docker Compose
- 🔄 **Real-time** data processing with Kafka
- ⚡ **Distributed** processing using Spark
- 🔄 **Workflow orchestration** with Airflow
- 📊 **Interactive visualization** of results

## Architecture

```mermaid
graph TD
    A[Airflow DAG] --> B[Generate Synthetic Data]
    B --> C[Produce to Kafka]
    C --> D[Spark Processing]
    D --> E[Visualization]
    
    subgraph Docker Containers
        F[Airflow Webserver]
        G[Airflow Scheduler]
        H[Kafka Broker]
        I[ZooKeeper]
        J[Spark Master]
        K[PostgreSQL]
    end
```

## Components

1. **Data Generation** (`data/synthetic_data.py`)
   - Generates synthetic airfoil noise data with realistic parameters
   - Includes frequency, angle of attack, chord length, and free stream velocity
   - Saves data to `/app/data/airfoil_noise.csv` in the container

2. **Kafka Integration** (`kafka/`)
   - Producer: Streams data to Kafka topic `airfoil-noise`
   - Uses Avro schema for data serialization
   - Handles connection retries and error recovery

3. **Spark Processing** (`spark/spark_consumer.py`)
   - Processes streaming data using Spark Structured Streaming
   - Performs real-time aggregations and analysis
   - Writes results to persistent storage

4. **Visualization** (`visualize/visualize.py`)
   - Generates interactive plots using Plotly
   - Creates dashboards for monitoring noise patterns
   - Exports visualizations as HTML/PNG

5. **Orchestration** (`airflow_dag/airfoil_dag.py`)
   - Defines the DAG with proper task dependencies
   - Handles scheduling and retries
   - Monitors pipeline health

## Prerequisites

- 🐳 Docker 20.10+
- 🐳 Docker Compose 2.0+
- 💻 4GB+ RAM recommended
- 🌐 Internet connection (for pulling Docker images)

## 🚀 Quick Start with Docker Compose

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd airfoil-noise-project
   ```

2. **Start all services**
   ```bash
   docker-compose up -d
   ```

3. **Access the Airflow UI**
   - Open: http://localhost:8081
   - Login: admin / admin123

4. **Verify services are running**
   ```bash
   # Check containers
   docker ps
   
   # Check Kafka topic
   docker exec -it kafka kafka-topics --list --bootstrap-server localhost:9092
   ```

## 🛠 Manual Setup (Alternative)

### 1. Start Kafka and Create Topic
```bash
docker-compose up -d zookeeper kafka

# Create Kafka topic
docker exec -it kafka kafka-topics --create \
  --topic airfoil-noise \
  --partitions 1 \
  --replication-factor 1 \
  --bootstrap-server localhost:9092
```

### 2. Start Airflow
```bash
docker-compose up -d airflow-webserver airflow-scheduler

# Create admin user (if needed)
docker exec -it airflow-webserver airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com \
  --password admin123
```

### 3. Start Spark
```bash
docker-compose up -d spark
```

## 🎯 Usage

1. **Access Airflow UI**
   - URL: http://localhost:8081
   - Credentials: admin / admin123

2. **Trigger the DAG**
   - Go to DAGs list
   - Find `airfoil_noise_analysis`
   - Click the play button (▶️) to trigger manually

3. **Monitor Pipeline**
   - View DAG runs in the Airflow UI
   - Check Spark UI at http://localhost:4040
   - Access visualizations in the `visualize` directory

## 🔍 Monitoring and Debugging

### View Logs
```bash
# Airflow logs
docker logs -f airflow-webserver

# Kafka logs
docker logs -f kafka

# Spark logs
docker logs -f spark
```

### Common Issues
- **Kafka connection errors**: Ensure Kafka is running and the topic exists
- **Volume mount issues**: Check file permissions in mounted directories
- **Port conflicts**: Verify ports 8081, 9092, 4040 are available

## 📂 Directory Structure

```
airfoil-noise-project/
├── .qodo/                     # Project configuration
├── airflow_dag/               # Airflow DAG definitions
│   └── airfoil_dag.py         # Main DAG file
├── data/                      # Data generation scripts
│   ├── synthetic_data.py      # Synthetic data generator
│   └── airfoil_noise.csv      # Generated dataset
├── kafka/                     # Kafka components
│   ├── kafka_producer.py      # Kafka producer
│   └── kafka_consumer.py      # Kafka consumer (if needed)
├── spark/                     # Spark processing
│   └── spark_consumer.py      # Spark streaming job
├── visualize/                 # Visualization scripts
│   └── visualize.py           # Data visualization
├── .gitignore                 # Git ignore file
├── docker-compose.yml         # Docker Compose configuration
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🔧 Services Configuration

| Service | Port | Description |
|---------|------|-------------|
| Airflow Webserver | 8081 | Web UI for monitoring DAGs |
| Kafka | 9092 | Message broker |
| ZooKeeper | 2181 | Kafka dependency |
| Spark Master | 7077 | Spark master node |
| Spark UI | 4040 | Web UI for Spark applications |
| PostgreSQL | 5432 | Airflow metadata database |

## 🚀 Development

### Adding New Features
1. Create a feature branch: `git checkout -b feature/new-analysis`
2. Make your changes
3. Test locally: `pytest tests/`
4. Submit a pull request

### Running Tests
```bash
# Install test dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Apache Software Foundation for Airflow, Kafka, and Spark
- The open-source community for valuable tools and libraries
- Contributors who helped improve this project

## 📧 Contact

For questions or feedback, please contact:
- Mustafa Ahmed
- Email: safsaftoto1998@gmail.com
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
