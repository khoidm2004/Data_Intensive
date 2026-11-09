nordicExtremeDayDF: DataFrame = (
    fullDF
    .filter(F.col("country").isin("Finland", "Sweden", "Norway", "Denmark", "Iceland"))
    .groupBy("country")
    .agg(
        F.min(F.struct("min_temp_c", "date")).alias("cold"),
        F.max(F.struct("max_temp_c", "date")).alias("hot"),
        F.max(F.struct("precipitation_mm", "date")).alias("precip")
    )
    .select(
        "country",
        F.col("cold.min_temp_c").alias("coldest_temp"), F.col("cold.date").alias("coldest_date"),
        F.col("hot.max_temp_c").alias("hottest_temp"), F.col("hot.date").alias("hottest_date"),
        F.col("precip.precipitation_mm").alias("max_rainfall"), F.col("precip.date").alias("rainiest_date")
    )
    .orderBy("country")
)

nordicCapitalExtremeDF: DataFrame = (
    fullDF
    .filter(F.col("country").isin("Finland", "Sweden", "Norway", "Denmark", "Iceland"))
    .filter(F.col("city_name") == F.col("capital"))
    .groupBy("country", "capital")
    .agg(
        F.min(F.struct("min_temp_c", "date")).alias("cold"),
        F.max(F.struct("max_temp_c", "date")).alias("hot"),
        F.max(F.struct("precipitation_mm", "date")).alias("precip")
    )
    .select(
        "country", "capital",
        F.col("cold.min_temp_c").alias("coldest_temp"), F.col("cold.date").alias("coldest_date"),
        F.col("hot.max_temp_c").alias("hottest_temp"), F.col("hot.date").alias("hottest_date"),
        F.col("precip.precipitation_mm").alias("max_rainfall"), F.col("precip.date").alias("rainiest_date")
    )
    .orderBy("country")
)

print("Extreme days in Nordic countries including measurements from all stations:")
nordicExtremeDayDF.show()

print("Extreme days in Nordic countries using only measurements from country capitals:")
nordicCapitalExtremeDF.show()
