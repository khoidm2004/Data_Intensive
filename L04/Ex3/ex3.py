wordCountRDD: RDD[tuple[str, int]] = wordsRDD.map(
    lambda word:(word,1)
).reduceByKey(lambda x,y:x+y)

longestWord: str = wordCountRDD.filter(
    lambda x: x[1] >= 100
).max(key=lambda x: len(x[0]))

commonWord, commonWordCount = wordCountRDD.filter(
    lambda x: len(x[0]) == 11
    and x[0].startswith("r")
    and x[0] != "represented"
).max(key=lambda x: x[1])

print("The first three items in wordCountRDD:")
_ = [print(f"word: '{item[0]}', count: {item[1]}") for item in wordCountRDD.take(3)]

print(f"The longest word that appears at least 100 times: '{longestWord}'")
print(f"The most common 11-letter word that is not 'represented' and starts with 'r': '{commonWord}' (appears {commonWordCount} times)")