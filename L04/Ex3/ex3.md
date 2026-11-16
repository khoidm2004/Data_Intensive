## Task 3 - Counting word occurrences with RDD

**Part 1:**

- Using the article collection data, create a pair RDD, `wordCountRDD`, where each row contains a distinct word and the count for how many times the word can be found in the collection.
    - Use the same word criteria as in task 2, i.e., ignore words which contain digits.

**Part 2:**

- Using the created pair RDD,
    - find the longest word that occurs at least `100` times in the article collection
    - find what is the most common 11-letter word that is not `represented` and starts with an `r`, and what is its count in the collection

You can assume that there is a unique answer to the tasks in part 2. \
(You can modify the given code and find the word and its count separately if that seems easier for you.)