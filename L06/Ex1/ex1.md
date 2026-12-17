## Task 1 - Read and write data in two formats

In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) the `exercises/ex6` folder contains data about car accidents in the USA. The same data is given in multiple formats, and it is a subset of the dataset in Kaggle, [https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents), which is released under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) license.

**Part 1**

Read the data into data frames from both CSV and Parquet source format. The CSV source uses `|` as the column separator and contains header rows.

Code for displaying the data and information about the source files is already included.

**Part 2**

Write the data from `df_csv` and `df_parquet` to the [Student container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/students/etag/%220x8DE33DC138647DB%22/defaultId//publicAccessVal/None) in both CSV and Parquet formats.

Note, since the data in both source data frames is the same, you can to use either one as the source when writing it to a new folder (regardless of the target format).