from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("BigDataJob").getOrCreate()
df = spark.read.csv("data/sample.csv", header=True)
df.show()
spark.stop()