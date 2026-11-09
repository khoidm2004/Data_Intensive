coldDayDF = (
    fullDF
    .groupBy("country", "region")
    .agg(F.min(F.struct("min_temp_c", "date")).alias("cold"))
    .select("country", "region", "cold.min_temp_c", "cold.date")
    .orderBy(F.col("min_temp_c").asc())
)

hotDayDF = (
    fullDF
    .groupBy("country", "region")
    .agg(F.max(F.struct("max_temp_c", "date")).alias("hot"))
    .select("country", "region", "hot.max_temp_c", "hot.date")
    .orderBy(F.col("max_temp_c").desc())
)

coldDayDF.limit(10).show(truncate=False)

hotDayDF.limit(10).show(truncate=False)

