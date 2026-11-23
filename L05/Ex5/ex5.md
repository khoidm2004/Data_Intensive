## Task 5 - Best-selling days with streaming data

**Background on the streaming data simulation**

In this exercise, in tasks 5-7, streaming data is simulated by copying CSV files from a source folder to a target folder. \
The target folder can thus be considered as streaming data source, with a new file appearing whenever a file is copied from the source.<br>
A helper function to handle the file copying is given in task 6 which you don't need to modify.<br>
The source folder from which the files are copied is in the shared container, and the target folder will be in [Student container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/students/etag/%220x8DE33DC138647DB%22/defaultId//publicAccessVal/None) where everyone has write permissions.

This task is about setting up a streaming data frame and the transformations for upcoming data. \
The resulting streaming data frames will be used in the following tasks.

**Part 1:**

- Create a streaming data frame, `streamingSalesDF`, for similar retailer sales data as was used in task 4. \
The streaming data frame should point to the folder in the students container, i.e., to the address given by `myStreamingFolder`.

Hint: Spark cannot infer the schema of streaming data, so you have to give it explicitly. You can assume that the streaming data will have the same format as the static data used in task 4, except that there will not be any header rows in the streaming data.

**Part 2:**

- Find the best-selling days using the streaming data frame from part 1.<br>
- Also, this time include the total number of individual items sold on each day in addition to the total sales in the result.

Note that in this task with the streaming data you don't need to limit the result only to the best six selling days like was done in task 4, part 1.