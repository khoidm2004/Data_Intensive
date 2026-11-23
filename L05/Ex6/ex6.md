## Task 6 - Running a streaming query

Test your streaming data solution from task 5 by creating and starting a streaming query.

The cell below this one contains helper scripts for copying the files (to simulate streaming data).<br>
The processing time for the streaming query might depend on the number of active users in Databricks.<br>
You might need to adjust the defined delays to get the system working as intended.

The options available for data stream writers: [https://learn.microsoft.com/en-us/azure/databricks/spark/api-options#stream-write-options](https://learn.microsoft.com/en-us/azure/databricks/spark/api-options#stream-write-options) \
And note that `AvailableNow` trigger does not work here because there are should be no files available in the target folder when the streaming query is started! \
The default trigger, "Processes data as soon as it arrives", is fine for this exercise.

