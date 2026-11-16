## Task 1 - Loading text data into an RDD

In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) the folder `exercises/ex4/wiki` contains texts from selected Wikipedia articles in raw text format. \
(included are the article on [Finland](https://en.wikipedia.org/wiki/Finland), and all directly linked articles marked as "Main article")

1. Load all articles into a single RDD, `wikitextsRDD`, with one text line as one element in the RDD.
2. Count the total number of lines in the article collection.
3. Count the number of empty lines and the number of non-empty lines in the article collection.
4. Pick the first 6 non-empty lines from the created RDD into variable `lines6`.