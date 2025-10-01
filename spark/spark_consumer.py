from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json
from pyspark.sql.types import StructType, StructField, FloatType

spark = SparkSession.builder     .appName("AirfoilNoiseAnalysis")     .getOrCreate()

schema = StructType([
    StructField("Frequency", FloatType(), True),
    StructField("Angle_of_Attack", FloatType(), True),
    StructField("Chord_Length", FloatType(), True),
    StructField("Free_Stream_Velocity", FloatType(), True),
    StructField("Suction_Side_Displacement_Thickness", FloatType(), True),
    StructField("Sound_Pressure_Level", FloatType(), True)
])

df = spark.read     .format("kafka")     .option("kafka.bootstrap.servers", "localhost:9092")     .option("subscribe", "airfoil_noise_topic")     .load()

df_parsed = df.select(from_json(col("value").cast("string"), schema).alias("data")).select("data.*")
df_result = df_parsed.groupBy("Frequency").avg("Sound_Pressure_Level")
df_result.show()