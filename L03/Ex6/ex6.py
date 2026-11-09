noAIRepos: list[str] = [
    row["repo"]
    for row in (
        commitsDF
        .filter(~F.col("is_merge"))
        .groupBy("repo")
        .agg(
            F.count("*").alias("total_commits"),
            F.sum(F.col("ai_assisted").cast("int")).alias("assisted_commits")
        )
        .filter(
            (F.col("total_commits") >= 100) &
            (F.col("assisted_commits") == 0)
        )
        .select("repo")
        .orderBy("repo")
        .collect()
    )
]

repoStatsDF: DataFrame = (
    commitsDF
    .filter(~F.col("is_merge"))
    .groupBy("repo")
    .agg(
        F.count("*").alias("commits"),
        F.countDistinct("author_id").alias("authors"),
        F.sum(F.col("ai_assisted").cast("int")).alias("assisted_commits")
    )
    .filter(
        (F.col("commits") >= 100) &
        (F.col("assisted_commits") >= 1)
    )
    .withColumn("ratio", F.col("assisted_commits") / F.col("commits"))
)

topAiDF: DataFrame = repoStatsDF.orderBy(F.col("ratio").desc()).limit(4)

bottomAiDF: DataFrame = repoStatsDF.orderBy(F.col("ratio").asc()).limit(4)

aiReposDF: DataFrame = (
    topAiDF.unionByName(bottomAiDF)
    .orderBy(F.col("ratio").desc())
    .select(
        "repo",
        "commits",
        "authors",
        F.round(F.col("ratio") * 100, 2).alias("assisted_percentage")
    )
)

print("The repositories with at least 100 commits and no AI-assisted commits (in alphabetical order):")
for repo in noAIRepos:
    print(f"- {repo}")

print("The repositiories with the most and the least AI usage:")
aiReposDF.show(truncate=False)