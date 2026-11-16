@dataclasses.dataclass(frozen=True)
class WordCount:
    word: str
    count: int

wordCountDF: DataFrame = wordsDF.groupBy("word").count()

longestWordFromDF: str = wordCountDF.filter(F.col("count") >= 100).orderBy(F.length(F.col("word")).desc()).first()["word"]

result = wordCountDF.filter(
    (F.length(F.col("word")) == 11) &
    (F.col("word").startswith("r")) &
    (F.col("word") != "represented")
).orderBy(
    F.col("count").desc()
).first()

askedWordCount: WordCount = WordCount(
    word = result["word"],
    count = result["count"]
)

print("The first three items in wordCountDF:")
_ = [print(f"word: '{item['word']}', count: {item['count']}") for item in wordCountDF.take(3)]