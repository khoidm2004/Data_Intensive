# some imports that might be required in the tasks
import time

from pyspark.ml.evaluation import RegressionEvaluator
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression, LinearRegressionModel

from pyspark.rdd import RDD
from pyspark.sql import DataFrame, Row
from pyspark.sql import functions as F
from pyspark.sql.streaming import StreamingQuery
from pyspark.sql.types import *

# helper function for removing all files from a given folder
def removeFiles(folder: str) -> None:
    try:
        files = dbutils.fs.ls(folder)
        for file in files:
            dbutils.fs.rm(file.path)
    except Exception:
        # the folder did not exist => do nothing
        pass

# the initial data for the linear regression tasks
hugeSequenceOfXYData: list[Row] = [
    (9.44, 14.41), (0.89, 1.77), (8.65, 12.47), (10.43, 15.43), (7.39, 11.03), (10.06, 15.18), (2.07, 3.19), (1.24, 1.45),
    (3.84, 5.45), (10.78, 16.51), (10.23, 16.11), (9.32, 13.96), (7.98, 12.32), (0.99, 1.02), (6.85, 9.62), (8.59, 13.39),
    (7.35, 10.44), (9.85, 15.26), (4.59, 7.26), (2.43, 3.35), (1.58, 2.71), (1.59, 2.2), (2.1, 2.95), (0.62, 0.47),
    (5.65, 9.02), (5.9, 9.58), (8.5, 12.39), (8.74, 13.73), (1.93, 3.37), (10.22, 15.03), (10.25, 15.63), (1.97, 2.96),
    (8.03, 12.03), (2.05, 3.23), (0.69, 0.9), (7.58, 11.01), (9.99, 14.83), (10.53, 15.92), (6.12, 9.48), (1.34, 2.83),
    (3.87, 5.27), (4.98, 7.21), (4.72, 6.48), (8.15, 12.19), (2.37, 3.45), (10.19, 15.16), (10.28, 15.39), (8.6, 12.76),
    (7.46, 11.11), (0.25, 0.41), (6.41, 9.55), (10.49, 15.61), (5.18, 7.92), (3.74, 6.18), (6.27, 9.25), (7.51, 11.11),
    (4.07, 6.63), (5.17, 6.95), (9.61, 14.85), (4.17, 6.31), (4.12, 6.31), (9.22, 13.96), (5.54, 8.2), (0.58, 0.46),
    (10.13, 14.68), (0.53, 1.25), (6.87, 10.0), (7.17, 10.35), (0.09, -0.55), (10.8, 16.6), (10.31, 15.96), (4.74, 6.53),
    (1.6, 2.31), (5.45, 7.84), (0.65, 1.02), (2.89, 3.93), (6.28, 9.21), (8.59, 13.05), (6.6, 10.51), (8.42, 12.91)
]
dataRows: list[Row] = [Row(x, y) for x, y in hugeSequenceOfXYData]
dataRDD: RDD[Row] = spark.sparkContext.parallelize(dataRows)

dataDF: DataFrame = spark.createDataFrame(dataRDD).toDF("x", "label")

trainingDF, testDF = dataDF.randomSplit([0.8, 0.2], seed=128)

vectorAssembler: VectorAssembler = VectorAssembler(
    inputCols=["x"],
    outputCol="features"
)

assembledTrainingDF: DataFrame = vectorAssembler.transform(trainingDF)

print(f"Training set size: {trainingDF.count()}")
print(f"Test set size: {testDF.count()}")
print("Training set (showing only the first 5 points):")
trainingDF.limit(5).show()

# print the schema and the first 5 rows of the assembled data frame:
assembledTrainingDF.printSchema()
assembledTrainingDF.limit(5).show()