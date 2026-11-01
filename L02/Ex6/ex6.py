titlesDF: DataFrame = (
    spark.read
    .option("header", "true")
    .option("multiLine", "true")
    .option("quote", "\"")
    .option("escape", "\"")
    .csv(
        "wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex2/netflix/netflix_titles_us_2022.csv",
        sep=",",
    )
    .select("title", "type", "description", "release_year", "runtime")
)  

inceptionDescription: str = titlesDF.filter(F.col("title") == "Inception").select("description").first()[0]  

inceptionDescription: str = titlesDF.filter(F.col("title") == "Inception").select("description").first()[0]

titlesDF.printSchema()
titlesDF.show(2, truncate=True)
print(f"\nInception: {inceptionDescription}")