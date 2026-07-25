from pyspark.sql.functions import *
from pyspark.sql.types import *


df = spark.read.csv("location")