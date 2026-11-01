## Task 1 - Weather data and the first rows from DataFrame

In the [Shared container](https://portal.azure.com/#view/Microsoft_Azure_Storage/ContainerMenuBlade/~/overview/storageAccountId/%2Fsubscriptions%2Fe0c78478-e7f8-429c-a25f-015eae9f54bb%2FresourceGroups%2Ftuni-cs320-f2026-rg%2Fproviders%2FMicrosoft.Storage%2FstorageAccounts%2Ftunics320f2026gen2/path/shared/etag/%220x8DE33DC133306E1%22/defaultId//publicAccessVal/None) in the `exercises/ex2/weather` folder is file `nordics_weather.csv` that contains weather data from Finland, Sweden, and Norway in CSV format.

The data is based on a dataset from Kaggle: [Finland, Norway, and Sweden Weather Data 2015-2019](https://www.kaggle.com/datasets/adamwurdits/finland-norway-and-sweden-weather-data-20152019).
The Kaggle page has further descriptions on the data and the units used in the data.

Part 1:

- Read the data from the CSV file into DataFrame called `weatherDF`. Let Spark infer the schema for the data.<br>
  Note that the column separator in the CSV file is a semicolon (`;`) instead of the default comma.
- Print out the schema of the created DataFrame. Study the schema and compare it to the data in the CSV file. Do they match?

Part 2:

- Fetch the first six rows of the weather data frame and print their contents.