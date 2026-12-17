## Task 2 - Add new rows to storage

- Create a new data frame based on the task 1 data that contains the `100` latest incidents (based on the starting time) in the city of `Dallas`.
    - Append a postfix `_Z1` to the IDs of these Dallas incidents, e.g., `A-3666323` should be replaced with `A-3666323_Z1`.
- Create a second new data frame based on the task 1 data that contains the `200` oldest incidents (based on the starting time) in the city of `Chicago`.
    - Append a postfix `_Z1` also to the IDs of these Chicago incidents, e.g., `A-3660347` should be replaced with `A-3660347_Z1`.
- Append the rows from both new data frames to the CSV storage and to the Parquet storage.<br>
  I.e., write the new rows in append mode in CSV format to folder given by `target_file_csv` and in Parquet format to folder given by `target_file_parquet`.
- Finally, read the data from the storages again to check that the appending was successful.