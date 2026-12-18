from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[2]").appName("CreditReview").getOrCreate()
payments = spark.read.csv("data/clean_payments.csv", header=True, inferSchema=True)
# TODO Independently reproduce Q5 and compare numerator and denominator with SQL.
spark.stop()
