## Task 7 - First Spark task: loading CSV data

The CSV file `numbers.csv` contains some data on how to spell numbers in different languages. The file is located in the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) in folder `exercises/ex1/numbers`.

As a reminder from the tutorial notebook: the path to be used is of the form: `wasbs://<container>@tunics320f2026gen2.blob.core.windows.net/<path>/<to>/<file_or_folder>`<br>
where `<container>` is either `shared` (for reading data) or `students` (for reading and writing data).

- Load the data from the file into a DataFrame (`numberDF`) and display it.
- Calculate the number of rows in the DataFrame using `numberDF`.