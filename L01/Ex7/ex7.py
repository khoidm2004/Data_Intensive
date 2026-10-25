from pyspark.sql import DataFrame

filePath = "wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex1/numbers/numbers.csv"

numberDF: DataFrame = spark.read.csv(filePath, header=True, inferSchema=True)

display(numberDF)

numberOfNumbers: float = numberDF.count()