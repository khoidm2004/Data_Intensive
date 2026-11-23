## Task 4 - Sales data

In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) the file `exercises/ex5/static/superstore_sales.csv` contains sales data from a retailer. The data is based on a dataset from [https://www.kaggle.com/datasets/soumyashanker/superstore-us](https://www.kaggle.com/datasets/soumyashanker/superstore-us). The dataset was made availabe without copyright to public domain: [CC0: Public Domain](https://creativecommons.org/publicdomain/zero/1.0/).

**Part 1:** Using static data for daily aggregations

- Read the data from the CSV file into a data frame called `staticSalesDF`.
- Calculate the total sales for each day, and show the six best selling days.
    - Each row has a sales record for a specific product.
    - The column `productPrice` contains the price for an individual product.
    - The column `productCount` contains the count for how many items were sold in the given sale.

**Part 2:** Using static data for year and sub category based aggregations in Los Angeles in the year 2017

- Calculate the total sales for each `subCategory` considering only sales in `Los Angeles` in 2017
- Order the result based on the sub category (alphabetically).