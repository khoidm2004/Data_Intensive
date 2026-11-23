# remove all files from myStreamingFolder before starting the streaming query to have a fresh run each time this cell is ran
removeFiles(myStreamingFolder)


# start the streaming query with "foreachBatch(showBatch)" (Python counterpart for the console sink)
laStreamingQuery: StreamingQuery = (
    streamingSalesDF
    .filter((F.col("city") == "Los Angeles") & (F.year(F.col("orderDate")) == 2017))
    .withColumn("saleTotal", F.col("productPrice") * F.col("productCount"))
    .groupBy("subCategory")
    .agg(
        F.sum("saleTotal").alias("totalSales"),
        F.count("*").alias("salesCount")
    )
    .writeStream
    .foreachBatch(showBatch)
    .outputMode("update")
    .start()
)


try:
    # copy the files to the target folder to simulate streaming data
    copyFiles(myStreamingFolder)

    # wait until all copied files have been processed
    laStreamingQuery.processAllAvailable()
finally:
    # always stop the streaming query, even if an error occurs or the cell is cancelled
    laStreamingQuery.stop()

# you might need to scroll down to see all the output