commitsDF: DataFrame = spark.read.parquet("wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex3/commits/")

monthlyCommitsDF: DataFrame = (
    commitsDF
    .filter(~F.col("is_merge"))
    .withColumn("month", F.month("author_datetime_utc"))
    .groupBy("month")
    .agg(
        F.count("*").alias("commits"),
        F.sum(F.col("ai_assisted").cast("int")).alias("assisted_commits")
    )
    .withColumn("unassisted_commits", F.col("commits") - F.col("assisted_commits"))
    .withColumn("assisted_percentage", F.round(F.col("assisted_commits") / F.col("commits") * 100, 2))
    .select("month", "commits", "unassisted_commits", "assisted_commits", "assisted_percentage")
    .orderBy("month")
)

monthlyCommitsDF.show(truncate=False)

