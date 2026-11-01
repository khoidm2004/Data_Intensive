## Task 6 - Netflix data

In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) in the `exercises/ex2/netflix` folder is file `netflix_titles_us_2022.csv` that contains information about the movie and TV shows that were available in Netflix streaming in United States at July 2022.

The data is from a dataset from Kaggle: [Netflix TV Shows and Movies](https://www.kaggle.com/datasets/victorsoeiro/netflix-tv-shows-and-movies).
The Kaggle page has the descriptions for the data.

**Part 1:**

- Read the data from the CSV file into data frame `titlesDF`.
- Only include columns about title name, type, description, release year, and runtime in the data frame.
- Note that in the CSV, the movie or show descriptions
    - can contain multiple lines
    - and double quotes (`"`) in the descriptions are marked with two double quote characters
        - for example, `bounty hunters (also referred to as ""Cowboys"")` \
          should be interpreted as `bounty hunters (also referred to as "Cowboys")`
- With the default settings, Spark CSV reader does not give the correct results. The available options related to reading in CSV files as DataFrames can be found at: [CSV file source options](https://spark.apache.org/docs/4.0.4/sql-data-sources-csv.html#data-source-option)

**Part 2:**

- Extract the description of the movie `Inception` to variable `inceptionDescription`.
