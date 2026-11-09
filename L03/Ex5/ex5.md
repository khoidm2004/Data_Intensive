## Task 5 - AI assisted commits

In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) the `exercises/ex3/commits` folder contains information on the commits (additions/modifications/deletions) made to some code repositories.

The data is from a dataset from Kaggle: [Who Writes AI Code? 1.3M Open-Source AI Commits](https://www.kaggle.com/datasets/abirambharathisa/who-writes-ai-code-1-3m-open-source-ai-commits). The dataset is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licence.
The Kaggle page has descriptions for the data.<br>
In this exercise only the commit data from the first nine months of 2026 is included, and the data was resaved to Parquet format.

Using the commit data, for each month in 2026 find

- the total number of commits that were not merge commits
- the total number of non-merge commits that were not marked as AI assisted
- the total number of non-merge commits that were marked as AI assisted
- the proportion of AI assisted non-merge commits (in percentages, rounded to two decimals)

Give the result as a DataFrame, `monthlyCommitsDF`, with one row per month and the data frame ordered such that January is given first.