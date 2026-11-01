# code for finding out how many movies (movieCount) and TV shows (showCount) are included in the dataset
movieCount :int = titlesDF.filter(F.col("type") == "MOVIE").count()
showCount :int = titlesDF.filter(F.col("type") == "SHOW").count()

# the movie and show counts for releases before 2010
titleCountDF = (
    titlesDF
    .filter(F.col("release_year") < 2010)
    .groupBy("release_year")
    .agg(
        F.count(F.when(F.upper(F.trim(F.col("type"))) == "MOVIE", True)).alias("movieCount"),
        F.count(F.when(F.upper(F.trim(F.col("type"))) == "SHOW", True)).alias("showCount"),
    )
    .orderBy((F.col("movieCount") + F.col("showCount")).desc(), F.col("release_year").desc())
    .limit(5)
)

print(f"Movies in the dataset:   {movieCount}")
print(f"TV shows in the dataset: {showCount}")

titleCountDF.show()
