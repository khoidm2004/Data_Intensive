wikitextsDF: DataFrame = spark.read.text("wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex4/wiki")

totalLinesInDF: int = wikitextsDF.count()

emptyLinesInDF: int = wikitextsDF.filter((F.col("value")) == "").count()

nonEmptyLinesInDF: int = wikitextsDF.filter((F.col("value")) != "").count()

first6Lines: list[str] = [
    row.value
    for row in wikitextsDF.filter(
        F.col("value") != ""
    ).limit(6).collect()
]


wordsDF: DataFrame = wikitextsDF.select(
    F.explode(
        F.split(F.col("value"), r"[ \t\n\r\f\v]+")
    ).alias("word")
).filter(
    (F.col("word") != "") &
    (~F.col("word").rlike("[0-9]"))
)

wordsInDataset: int = wordsDF.count()

distinctWordsInDataset: int = wordsDF.distinct().count()

print(f"The total number of lines:     {totalLinesInDF}")
print(f"The number of empty lines:      {emptyLinesInDF}")
print(f"The number of non-empty lines:  {nonEmptyLinesInDF}")
print("====================================")
# Print the first 120 characters of the first 6 non-empty lines
print(*[line[:120] for line in first6Lines], sep="\n")
# Use show(1) to show the first line
wikitextsDF.show(1)

print(f"The total number of words not containing digits:          {wordsInDataset}")
print(f"The total number of distinct words not containing digits:  {distinctWordsInDataset}")