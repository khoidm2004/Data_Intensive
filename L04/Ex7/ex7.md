## Task 7 - Letter occurrences in text with DataFrames

Do task 4 again, but this time using the higher level `Dataset` instead of the low level `RDD`.<br>

Using the article collection data and considering only text lines that have at least `50` characters, \
create a `DataFrame`, `lettersDF`, where each row contains

- the letters from English alphabet (from `a` to `z`) that appear at least `15` times on average on each line,
- and the average number of times each letter appears in a line in the source data.
    - when calculating the average, count both the lowercase and the uppercase characters from the line, \
      i.e., both `a` and `A` should be considered when calculating the average occurrence of `a`

Order the DataFrame such that the most common letter is given first. \
Finally, collect the data from `lettersDF` to a list of data class `LetterAverage` instances, `letterAverages`.