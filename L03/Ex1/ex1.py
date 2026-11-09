# some imports that might be required in the tasks
from pyspark.sql import Column
from pyspark.sql import DataFrame
from pyspark.sql import Row
from pyspark.sql import functions as F
from pyspark.sql.types import *

weatherDF: DataFrame = spark.read.parquet("wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex3/weather/measurements/daily_weather.parquet")

cityDF: DataFrame = spark.read.csv("wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex3/weather/metadata/cities.csv")

print("The first 5 rows of the weather data")
display(weatherDF.limit(5))

print("The first 5 rows of the city data")
display(cityDF.limit(5))

print("The first 5 rows of the country data")
display(countryDF.limit(5))