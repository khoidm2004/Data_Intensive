weatherDF: DataFrame = spark.read.csv("wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex2/weather/nordics_weather.csv", header=True, inferSchema=True, sep = ";")

# Code that prints out the schema for weatherDF
weatherDF.printSchema()

weatherSample: list[Row] = weatherDF.take(6)

print("The first six rows of the weather data:")
print(*[list(row.asDict().values()) for row in weatherSample], sep="\n")  # prints each Row to its own line