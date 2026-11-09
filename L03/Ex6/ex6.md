## Task 6 - Repositories and AI assistance

Use the commit data from task 5. Only non merge commits should be considered for the tasks.

**Part 1:**

- Find the repositories that had at least `100` commits but `none` of the commits where marked as AI assisted.
- Store the repository names to `noAIRepos` as a list of strings.

**Part 2**

Considering only repositories which had at least `100` commits and at least `one` AI assisted commit

- Find the four repositories which had the highest AI usage proportionally (assisted commits / total commits).
- Find the four repositories which had the lowest AI usage proportionally (assisted commits / total commits).
- Store the results for both queries in a single DataFrame, `aiReposDF`.
    - In the DataFrame include for each resulting repository
        - the repository name
        - the number of unique authors who have made non-merge commits
        - the total number of non-merge commits
        - the percentage of AI assisted non-merge commits