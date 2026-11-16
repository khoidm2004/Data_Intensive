## Task 4 - Letter occurrences in text

Using the article collection data and considering only text lines that have at least `50` characters, \
create a pair RDD, `lettersRDD`, where each row contains

- the letters from English alphabet (from `a` to `z`) that appear at least `15` times on average on each line,
- and the average number of times each letter appears in a line in the source data.
    - when calculating the average, count both the lowercase and the uppercase characters from the line, \
      i.e., both `a` and `A` should be considered when calculating the average occurrence of `a`

Order the RDD such that the most common letter is given first.