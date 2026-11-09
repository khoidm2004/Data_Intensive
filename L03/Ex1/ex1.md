## Task 1 - Data to DataFrames

The data used in tasks 1-4 is weather data that is based on a dataset from Kaggle: [The Weather Dataset](https://www.kaggle.com/datasets/guillemservera/global-daily-climate-data).<br>

In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) in the `exercises/ex3/weather` folder, there are two subfolders: `measurements` and `metadata`.

- `measurements` folder contains daily weather data in Parquet format in file `daily_weather.parquet`.
- `metadata` folder contains two separate CSV files, `cities.csv` and `countries.csv`

Some columns and rows have been removed from the original dataset for this task. For the remaining columns, the Kaggle page has further descriptions on the data.

Parquet is a column-oriented data file format designed for efficient data storage and retrieval. Unlike CSV files, the data given in Parquet format is not as easy to preview without Spark. But if you really want, for example, the [Parquet Visualizer](https://marketplace.visualstudio.com/items?itemName=lucien-martijn.parquet-visualizer) Visual Studio Code extension can be used to browse the data contained in a Parquet file. However, understanding the format is not necessary for this exercise. The format will be discussed in more detail during the lectures later in the course. What is good to know at this point, is that a Parquet file contains metadata about the included columns and their data types, and thus Spark does not need to be given any additional options (unlike with CSV files).

##### The task

- Load the daily weather data into DataFrame `weatherDF`.
- Load the city related metadata into DataFrame `cityDF`.
- Load the country related metadata into DataFrame `countryDF`.