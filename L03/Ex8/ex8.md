## Task 8 - Theory questions

Using your own words, answer the following questions:

- The operations that are used with DataFrames can be divided into transformations and actions.
    1. How would you describe transformations? Give some examples on transformations.
    2. What is the difference between narrow and wide transformations?
    3. How do actions differ from transformation? Give some examples on actions.
- Lazy evaluation has been mentioned in the course.
    4. What does lazy evaluation mean, and why is understanding lazy evaluation important when using Spark?

Extensive answers are not required here.<br>
If your answers do not fit into one screen, you have likely written more than what was expected.


1. Transformation are operations that create new DataFrame from an existing Dataframe by modifying, filtering, etc. (Example:filtering data where age > 50)
2. Narrow transformations process data locally within partitions, while wide transformation require data shuffling across partitions
3. The main difference is that transformation create a new DataFrame, while actions execute the operations and a result or write data somewhere. (Example: display rows, count rows)
4. 
- Lazy evalution means Spark does not execute transformation immediately. It records the operations in plans and waits until an action is called to execute them. 
- Lazy evaluation important due to 3 reasons:
    - Optimization: Spark can analyze the execution plan and optimize operations before executing them
    - Performamce: Spark can combine and reorder operations to reduce unncessary computation and data movement
    - Resource efficiency: Spark only executes the transformation needed to produce the requested result