# some imports that might be required in the tasks
from functools import reduce

from delta.tables import DeltaTable
from pyspark.sql import DataFrame
from pyspark.sql import functions as F
from pyspark.sql.types import *

# some helper functions used in this exercise

def sizeInKB(sizeInBytes: int) -> float:
    return round(sizeInBytes/1024, 2)
def sizeInMB(sizeInBytes: int) -> float:
    return round(sizeInBytes/1024/1024, 2)
def folderSizeInKB(filePath: str) -> float:
    return sizeInKB(sum(file_info.size for file_info in dbutils.fs.ls(filePath)))

# print the files and their sizes from the target path
def printStorage(path: str) -> None:
    def getStorageSize(currentPath: str) -> int:
        # using Databricks utilities to get the list of the files in the path
        fileInformation: list[com.databricks.backend.daemon.dbutils.FileInfo] = dbutils.fs.ls(currentPath)
        sizes = []
        for file_info in fileInformation:
            if file_info.isDir():
                sizes.append(getStorageSize(file_info.path))
            elif not file_info.name.startswith("_"):
                print(f"{sizeInMB(file_info.size)} MB --- {file_info.path}")
                sizes.append(file_info.size)
        return sum(sizes)

    sizeInBytes = getStorageSize(path)
    print(f"Total size: {sizeInMB(sizeInBytes)} MB")

# remove all files and folders from the target path
def cleanTargetFolder(path: str) -> None:
    try:
        for file_info in dbutils.fs.ls(path):
            if file_info.isDir():
                cleanTargetFolder(file_info.path)
            try:
                dbutils.fs.rm(path, recurse=True)
            except:
                pass
    except:
        pass

# Print column types in a nice format
def printColumnTypes(inputDF: DataFrame) -> None:
    maxColumnLength: int = max(len(column) for column in inputDF.columns)
    for column_name, column_type in inputDF.dtypes:
        print(f"{column_name}   {' ' * (maxColumnLength - len(column_name))}{column_type.capitalize()}Type")

# Returns a limited sample of the input data frame
def getTestDF(
    inputDF: DataFrame,
    ids: list[str] = ["Z1", "Z2"],
    limitRows: int = 2,
    idColumn: str = "ID",
    nonOrigIdentifier: str = "_"
) -> DataFrame:
    origSample: DataFrame = inputDF \
        .filter(~F.col(idColumn).contains(nonOrigIdentifier)) \
        .limit(limitRows)
    extraSample: DataFrame = reduce(
        lambda df1, df2: df1.union(df2),
        [inputDF.filter(F.col(idColumn).endswith(id)).limit(limitRows) for id in ids]
     )

    return origSample.union(extraSample)

    # Fill in your name (or some other unique identifier). This will be used to identify your target folder for the exercise.
student_name: str = "khoi_do"

source_path: str = "wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex6/"
target_path: str = f"wasbs://students@tunics320f2026gen2.blob.core.windows.net/ex6/{student_name}/"
data_name: str = "accidents"

source_csv_folder: str = source_path + f"{data_name}_csv"

# create and display the data from CSV source
df_csv: DataFrame = spark.read.option("header", "true") \
    .option("inferSchema", "true").csv(source_csv_folder, sep="|").select(
    F.col("ID"),
    F.col("Start_Time"),
    F.col("End_Time"),
    F.col("Description"),

)

df_csv.show(5, truncate=False)

# Typically, a some more suitable file format would be used, like Parquet.
# With Parquet column format is stored in the file itself, so there is no need for schema inference or explicit schema.
source_parquet_folder: str = source_path + f"{data_name}_parquet"

# create and display the data from Parquet source
df_parquet: DataFrame = spark.read.parquet(source_parquet_folder)

df_parquet.show(5, truncate=False)

# print the list of source files for the different file formats
print("CSV files:")
printStorage(source_csv_folder)

print("\nParquet files:")
printStorage(source_parquet_folder)

# The schemas for both data frames should be the same (as long as both datasets have been correctly loaded)
print("===== CSV types =====")
printColumnTypes(df_csv)
print("\n===== Parquet types =====")
printColumnTypes(df_parquet)

# remove all previously written files from the target folder first
cleanTargetFolder(target_path)

# the target paths for both CSV and Parquet
target_file_csv: str = target_path + data_name + "_csv"
target_file_parquet: str = target_path + data_name + "_parquet"

# write the data from part 1 in CSV format to the path given by target_file_csv
df_csv.write.mode("overwrite").option("header", True).option("sep", "|").csv(target_file_csv)

# write the data from part 1 in Parquet format to the path given by target_file_parquet
df_parquet.write.mode("overwrite").parquet(target_file_parquet)

# Check the written files:
printStorage(target_file_csv)
printStorage(target_file_parquet)

# Both with CSV and Parquet, the data can be divided into multiple files depending on how many workers were doing the writing.
# If a single file is needed, you can force the output into a single file with "coalesce(1)" before the write command
# This will make the writing less efficient, especially for larger datasets. (and is not needed in this exercise)
# There are some additional small metadata files (_SUCCESS, _committed, _started, .crc) that are not displayed in this output and that can be ignored in this exercise.