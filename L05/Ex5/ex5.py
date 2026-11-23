# identifier for your target folder to separate your streaming test from the others running at the same time
# this should only contain alphanumeric characters or underscores
myStreamingIdentifier: str = "Khoi_Do"  # for example: "my_very_unique_identifier" or "firstname_lastname"

# setup the address for your folder in the students container in the Azure storage
myStreamingFolder: str = f"wasbs://students@tunics320f2026gen2.blob.core.windows.net/ex5/{myStreamingIdentifier}/"
# Ensure the folder exists and is empty in the Azure storage when creating the streaming data frame
dbutils.fs.mkdirs(myStreamingFolder)
removeFiles(myStreamingFolder)

salesSchema: StructType = StructType([
    StructField("orderId", StringType()),
    StructField("orderDate", DateType()),
    StructField("customerId", StringType()),
    StructField("country", StringType()),
    StructField("city", StringType()),
    StructField("productId", StringType()),
    StructField("category", StringType()),
    StructField("subCategory", StringType()),
    StructField("productPrice", DoubleType()),
    StructField("productCount", IntegerType()),
    StructField("shipDate", DateType()),
    StructField("shipMode", StringType())
])

streamingSalesDF: DataFrame = spark.readStream.schema(salesSchema).csv(myStreamingFolder, sep=";")

streamingBestDaysDF: DataFrame = (
    streamingSalesDF
    .withColumn("saleTotal", F.col("productPrice") * F.col("productCount"))
    .groupBy("orderDate")
    .agg(
        F.sum("saleTotal").alias("totalPrice"),
        F.sum("productCount").alias("totalCount")
    )
    .orderBy(F.desc("totalPrice"))
)

# Note that no data should be read into the streaming data frames yet.
# However, the schema for the results can be checked:
streamingBestDaysDF.printSchema()

# And we can check that the target folder is currently empty:
print(f"Files in the target folder before starting the stream: {len(dbutils.fs.ls(myStreamingFolder))}")