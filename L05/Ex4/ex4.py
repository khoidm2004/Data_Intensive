filePath="wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex5/static/superstore_sales.csv"

staticSalesDF: DataFrame = spark.read.csv(filePath, header=True, inferSchema=True, sep=";")

staticBestDaysDF: DataFrame = (
    staticSalesDF
    .withColumn("saleTotal", F.col("productPrice") * F.col("productCount"))
    .groupBy("orderDate")
    .agg(F.sum("saleTotal").alias("totalSales"))
    .orderBy(F.desc("totalSales"))
    .limit(6)
)

staticLASalesDF: DataFrame =(
    staticSalesDF
    .filter((F.col("city") == "Los Angeles") & (F.year(F.col("orderDate")) == 2017))
    .withColumn("saleTotal", F.col("productPrice") * F.col("productCount"))
    .groupBy("subCategory")
    .agg(F.sum("saleTotal").alias("totalSales"))
    .orderBy("subCategory")
)

print("The best selling days with the static data:")
staticBestDaysDF.show()

print("The sales in Los Angeles with the static data:")
staticLASalesDF.show()