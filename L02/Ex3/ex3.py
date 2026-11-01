weatherDFWithNewColumns: DataFrame = weatherDF.withColumns({
    "measurement_year": F.year((F.col("date"))),
    "measurement_month": F.month((F.col("date")))
})

# code that prints out the schema and the first three rows for weatherDFWithNewColumns
weatherDFWithNewColumns.printSchema()
data = weatherDFWithNewColumns.take(3)

for row in data:
    print(list(row))