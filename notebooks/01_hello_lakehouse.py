# Databricks notebook source
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

df = spark.sql("""
    SELECT id, miasto, current_timestamp() AS loaded_at 
    FROM VALUES (1, 'Warszawa'), (2, 'Rzeszów') AS t(id, miasto)
""")

# COMMAND ----------

df.write.format("delta").mode("overwrite").saveAsTable("bzp.bronze.hello_lakehouse")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM bzp.bronze.hello_lakehouse
