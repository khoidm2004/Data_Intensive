newData = spark.createDataFrame([
    (-2.7,),
    (3.14159,),
    (9.9,),
    (11.11,),
    (22.22,),
    (123.45,)
], ["X"])

newPredictions: DataFrame = lrModel.transform(vectorAssembler.transform(newData))

newPredictions.select("X", "prediction").show()