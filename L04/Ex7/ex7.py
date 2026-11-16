@dataclasses.dataclass(frozen=True)
class LetterAverage:
    letter: str
    average: float

longLinesDF: DataFrame = wikitextsDF.filter(
    F.length(F.col("value")) >= 50
)                                       

numberOfLines = longLinesDF.count()

lowerLine = F.lower(F.col("value"))

lettersDF: DataFrame = longLinesDF.select(
    F.explode(
        F.array(*[
            F.struct(
                F.lit(letter).alias("letter"),
                (
                    F.length(lowerLine) - F.length(F.regexp_replace(lowerLine, letter, ""))
                ).alias("count")
            )
            for letter in alphabet
        ])
    ).alias("lc")
).select(
    "lc.letter", "lc.count"
).groupBy("letter").agg(
    F.avg("count").alias("average")
).filter(
    F.col("average") >= 15
).orderBy(
    F.col("average").desc()
)

letterAverages: list[LetterAverage] = [
    LetterAverage(
        letter = row["letter"],
        average = row["average"]
    )
    for row in lettersDF.collect()
]