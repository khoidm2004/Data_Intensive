## Task 7 - Los Angeles sales with the streaming data

- Use `streamingSalesDF` from part 1 of task 5 as the starting point.
    - I.e., use the same target folder as in the previous task.
- Consider only sales in `Los Angeles` in the year `2017`.
- Calculate the total sales for each `subCategory`.
- Add a count for the total number of sales in each sub category to the results.
- Create a streaming query, `laStreamingQuery`, for the calculation
    - This time use the `update` mode instead of complete mode like in task 6.
    - No ordering for the results is necessary (since sorting is not supported for update mode).