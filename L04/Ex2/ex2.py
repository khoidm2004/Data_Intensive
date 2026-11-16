wordsRDD: RDD[str] = wikitextsRDD.flatMap(
    lambda line: re.split(r"[ \t\n\r\f\v]+", line)
).filter(
    lambda word: len(word) > 0 and not any(c in "0123456789" for c in word)
)

numberOfWords: int = wordsRDD.count()

numberOfDistinctWords: int = wordsRDD.distinct().count()

print(f"The total number of words not containing digits:          {numberOfWords}")
print(f"The total number of distinct words not containing digits:  {numberOfDistinctWords}")