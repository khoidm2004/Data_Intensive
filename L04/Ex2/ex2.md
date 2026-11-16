## Task 2 - Counting the number of words

Using the RDD from task 1 as a starting point:

- Create `wordsRdd` where each row contains one word with the following rules for words:
    - The word must have at least one character.
    - The word must not contain any numbers, i.e. the digits 0-9.
- Calculate the total number of words in the article collection using `wordsRDD`.
- Calculate the total number of distinct words in the article collection using the same criteria for the words.

You can assume that words in the same line in the original text are separated from each other in the article collection

- either by a standard space character (` `)
- or by a tab character (`\t`).

In this exercise, you should ignore capitalization, parenthesis, and any otherwise unmentioned punctuation characters. \
I.e., "`word`", "`Word`", "`WORD`", "`word.`", "`(word`", and "`word).`" should all be considered as valid and distinct words for this task.