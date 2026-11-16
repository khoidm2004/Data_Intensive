# some imports that might be required in the tasks
import dataclasses
import re

from pyspark.rdd import RDD
from pyspark.sql import DataFrame, Row
from pyspark.sql import functions as F
from pyspark.sql.types import *

wikitextsRDD: RDD[str] = sc.textFile("wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex4/wiki")

numberOfLinesTotal: int = wikitextsRDD.count()

numberOfEmptyLines: int = wikitextsRDD.filter(lambda line: line == "").count()

numberOfNonEmptyLines: int = wikitextsRDD.filter(lambda line: line != "").count()

lines6: list[str] = wikitextsRDD.filter(lambda line: line.strip() != "").take(6)

print(f"The total number of lines:     {numberOfLinesTotal}")
print(f"The number of empty lines:      {numberOfEmptyLines}")
print(f"The number of non-empty lines:  {numberOfNonEmptyLines}")
print("====================================")
# Print the first 120 characters of the first 6 non-empty lines
print(*[line[:120] for line in lines6], sep="\n")