import string
alphabet: str = string.ascii_lowercase

longLinesRDD : RDD[str] = wikitextsRDD.filter(lambda line: len(line) > 50)

numberOfLines: int = longLinesRDD.count()

letterCountsRDD: RDD[tuple[str, int]] = longLinesRDD.flatMap(
    lambda line: [
        (letter, line.lower().count(letter))
        for letter in alphabet
    ]
)

lettersRDD: RDD[tuple[str, float]] = letterCountsRDD.reduceByKey(
    lambda a, b: a + b
).mapValues(
    lambda total: total / numberOfLines
).filter(
    lambda x: x[1] >= 15
).sortBy(
    lambda x: x[1],
    ascending=False
)

print("The average number of times the letters appear in the source data lines:")
for row in lettersRDD.collect():
    print(f"Letter '{row[0]}': => average: {row[1]}")