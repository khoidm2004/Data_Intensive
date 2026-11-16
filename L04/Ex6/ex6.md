## Task 6 - Counting word occurrences with DataFrame

Do task 3 again, but this time using the higher level `DataFrame` instead of the low level `RDD`.<br>
Also, this time you should use the given data class `WordCount` in the final result instead of `(str, int)` tuple like in task 3 with the RDD.

**Part 1:**

- Using the article collection data, create a `DataFrame`, `wordCountDF`, where each row contains a distinct word and the count for how many times the word can be found in the collection.
    - Use the same word criteria as in task 2, i.e., ignore words which contain digits.

**Part 2:**

- Using the created Dataset,
    - find the longest word that occurs at least `100` times in the article collection
    - find what is the most common 11-letter word that is not `represented` and starts with an `r`, and what is its count in the collection
        - The straightforward way is to fully utilize the case class to determine the word and its count together. \
          However, you can determine the word and its count separately if you want, but give the result as an instance of the case class.