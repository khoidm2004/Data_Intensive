yearlyTemperatureDF: DataFrame = (
    weatherDF
    .withColumn("year", F.year(F.col("date")))
    .groupBy("year")
    .agg(
        F.min("temperature_min"), 
        F.max("temperature_max"),
        F.avg("temperature_avg"), 
    ).orderBy(F.col("year").desc())  
)  

yearlyTemperatureDF.show()