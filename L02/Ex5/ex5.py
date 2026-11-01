avgFinlandDF: DataFrame = (
    weatherDF
    .withColumn("month", F.month(F.col("date")))
    .filter(
        (F.col("country") == "Finland") & 
        (F.year(F.col("date")) == "2018")
    )
    .groupBy("month")
    .agg(
        F.round(F.avg("precipitation"),2).alias("precipitation_avg"),
        F.round(F.avg("snow_depth"),2).alias("snow_depth_avg"),
    ).orderBy(F.col("month").asc())
)

avgFinlandDF.show()