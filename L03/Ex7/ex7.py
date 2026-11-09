mayDF = commitsDF.filter(
    (~F.col("is_merge")) &
    (F.year("author_datetime_utc") == 2026) &
    (F.month("author_datetime_utc") == 5) &
    (F.col("ai_assisted") == True)
)

qualifiedToolsDF = (
    mayDF
    .groupBy("ai_tool")
    .agg(F.count("*").alias("commits"))
    .filter(F.col("commits") >= 100)
)

# tool names ordered by May usage (most used first) -> controls pivot column order
toolOrder: list[str] = [
    row["ai_tool"]
    for row in qualifiedToolsDF.orderBy(F.col("commits").desc()).collect()
]

monthlyToolUsageDF: DataFrame = (
    commitsDF
    .filter(
        (~F.col("is_merge")) &
        (F.year("author_datetime_utc") == 2026) &
        (F.col("ai_assisted") == True)
    )
    .filter(F.col("ai_tool").isin(toolOrder))
    .withColumn("month", F.month("author_datetime_utc"))
    .groupBy("month")
    .pivot("ai_tool", toolOrder)
    .agg(F.count(F.lit(1)))
    .fillna(0)
    .orderBy("month")
)

print("The monthly commits with AI tools (considering the most popular AI tools in May:")
monthlyToolUsageDF.show()