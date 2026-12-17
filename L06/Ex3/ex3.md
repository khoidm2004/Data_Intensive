## Task 3 - Append modified rows

In the previous task, appending new rows was successful because the new data had the same schema as the original data.<br>
In this task, we try to append data with a modified schema to the CSV and Parquet storages.

- Create a new data frame based on all rows from `df_new_rows_dallas` and `df_new_rows_chicago` from task 2. The data frame should be modified in the following way:
    - The values in the `ID` column should have a postfix `_Z2` instead of `_Z1`. E.g., `A-3660347_Z1` should be replaced with `A-3660347_Z2`.
    - A new column `AddedColumn1` should be added with values `"prefix-CITY"` where `CITY` is replaced by the city of the incident.
    - A new column `AddedColumn2` should be added with a constant value `"Constant"`.
    - The column `Temperature_F` should be renamed to `Temperature_C` and the Fahrenheit values should be transformed to Celsius values.
        - Example of the temperature transformation: `49.0 °F` = `(49.0 - 32) / 9 * 5 °C` = `9.4444 °C`
    - The column `Description` should be removed.
- Then append these modified rows to both the CSV storage and the Parquet storage.