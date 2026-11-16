## Task 8 - Theory questions

Using your own words, answer the following questions:

Spark provides both low-level APIs (RDDs) and high-level APIs (DataFrames and Datasets) for data processing.

1. When should you prefer using RDDs over DataFrames/Datasets?
2. And when should you prefer using DataFrames/Datasets over RDDs?
3. What similarities are can be observed when comparing working with RDDs to working with DataFrames/Datasets?
4. And what are the main differences when comparing RDDs to DataFrames/Datasets?

Extensive answers are not required here.<br>
If your answers do not fit into one screen, you have likely written more than what was expected.

1. I will use RDD when working with unstructed data or when complex transformations require low-level control over distribured data processing.
2. I will use DataFrames/Datasets when working with structured or semi-structured data and when you want better performance through Spark's built-in optimizations.
3. Both of them support distributed and parallel processing, lazy evaluation, transformations and actions. They are immutable and provide fault tolerance.
4. RDDs provide low-level control over distributed data processing without requiring a predefined schema. DataFrames/Datasets organize data into structured rows and columns, support schema management, and provide automatic query optimization. Therefore, DataFrames/Datasets are generally more efficient and easier to use for structured data processing, while RDDs offer greater flexibility for custom transformations.