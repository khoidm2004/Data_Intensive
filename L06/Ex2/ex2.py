dallas_rows: int = 100
chicago_rows: int = 200

# New data frame with Dallas accidents that will be appended to the storage
df_new_rows_dallas: DataFrame = df_parquet.filter(F.col("City") == "Dallas").orderBy(F.col("Start_Time").desc()).limit(dallas_rows).withColumn("ID",F.concat(F.col("ID"), F.lit("_Z1")))

# New data frame with Chicago accidents that will be appended to the storage))

# New data frame with Chicago accidents that will be appended to the storage
df_new_rows_chicago: DataFrame = df_parquet.filter(F.col("City") == "Chicago").orderBy(F.col("Start_Time").asc()).limit(chicago_rows).withColumn("ID",F.concat(F.col("ID"), F.lit("_Z1")))

# print out the first 2 rows of the new data frames
df_new_rows_dallas.show(2)
df_new_rows_chicago.show(2)

# Append the new rows to CSV storage:
df_new_rows_dallas.write.mode("append").option("header", True).option("sep", "|").csv(target_file_csv)

# Append the new rows to Parquet storage:
df_new_rows_dallas.write.mode("append").parquet(target_file_parquet)

# Read the merged data from the CSV files to check that the new rows have been stored
df_new_csv: DataFrame = spark.read.option("header", "true").option("sep", "|").csv(target_file_csv)

# Read the merged data from the Parquet files to check that the new rows have been stored
df_new_parquet: DataFrame = spark.read.parquet(target_file_parquet)

print(f"Old DF had {df_parquet.count()} rows and we are adding {dallas_rows + chicago_rows} rows ", end="")
print(f"=> we should have {df_parquet.count() + dallas_rows + chicago_rows} in the merged data.")
print("==========================================================")
print(f"Old     CSV DF had {df_csv.count()} rows and new DF has {df_new_csv.count()} rows.")
print(f"Old Parquet DF had {df_parquet.count()} rows and new DF has {df_new_parquet.count()} rows.")