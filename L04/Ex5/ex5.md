## Task 5 - Handling text data with DataFrames

In this task, the same Wikipedia article collection as in the RDD tasks 1-4 is used.<br>
In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) the folder `exercises/ex4/wiki` contains the texts from selected Wikipedia articles in raw text format. \
(included are the article on [Finland](https://en.wikipedia.org/wiki/Finland), and all directly linked articles marked as "Main article")

Scala supports Datasets, which are typed DataFrames, and the corresponding Scala task is about using them instead of RDDs to redo tasks 1 and 2.<br>
The Datasets are not supported by pyspark, thus this Python task is about using DataFrames instead.

In Scala `DataFrame` is an alias to `Dataset[Row]` where Row is a generic class that can contain any kind of row.<br>
Instead of the generic DataFrame, data can also be handled with Spark using typed Datasets.

**Part 1:**

- Do task 1 again, but this time using the higher level `DataFrame` instead of the low level `RDD`.
    1. Load all articles into a single `DataFrame`, `wikitextsDF`, with one text line as one element in the DataFrame.
    2. Count the total number of lines in the article collection.
    3. Count the number of empty lines and the number of non-empty lines in the article collection.
    4. Pick the first 6 non-empty lines from the created Dataset into variable `first6Lines`.

**Part 2:**

- Do task 2 again, but this time using the higher level `DataFrame` instead of the low level `RDD`.
- Using the DataFrame from first part of this task as a starting point:
    - Create `wordsDF` where each row contains one word with the following rules for words:
        - The word must have at least one character.
        - The word must not contain any numbers, i.e. the digits 0-9.
    - Calculate the total number of words in the article collection using `wordsDF`.
    - Calculate the total number of distinct words in the article collection using the same criteria for the words.

You can assume that words in the same line in the original text are separated from each other in the article collection

- either by a standard space character (` `)
- or by a tab character (`\t`).

In this exercise, you should ignore capitalization, parenthesis, and any otherwise unmentioned punctuation characters. \
I.e., "`word`", "`Word`", "`WORD`", "`word.`", "`(word`", and "`word).`" should all be considered as valid and distinct words for this task.