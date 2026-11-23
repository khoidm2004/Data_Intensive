## Task 1 - Linear regression - Data for training and testing

### Background

In statistics, Simple linear regression is a linear regression model with a single explanatory variable.
That is, it concerns two-dimensional sample points with one independent variable and one dependent variable
(conventionally, the x and y coordinates in a Cartesian coordinate system) and finds a linear function (a non-vertical straight line)
that, as accurately as possible, predicts the dependent variable values as a function of the independent variable.
The adjective simple refers to the fact that the outcome variable is related to a single predictor. Wikipedia: [Simple linear regression](https://en.wikipedia.org/wiki/Simple_linear_regression)

You are given an RDD of Rows, `dataRDD`, where the first element are the `x` and the second the `y` values.<br>
We are aiming at finding a simple linear regression model for the dataset using Spark ML library. I.e. find a function `f` so that `y = f(x)` (for the 2-dimensional case `f(x)=ax+b`).

### Task instructions

**Part 1:**

Transform the given `dataRDD` to a DataFrame `dataDF`, with two columns `X` (of type Double) and `label` (of type Double).
(`label` used here because that is the default dependent variable name in Spark ML library)

Then split the rows in the data frame into training and testing data frames.

**Part 2:**

To be able to use the ML algorithms in Spark, the input data must be given as a vector in one column. \
To make it easy to transform the input data into this vector format, Spark offers `VectorAssembler` objects.

Create a `VectorAssembler` for mapping the input column `X` to `features` column. \
And apply it to training data frame, `trainingDF,` in order to create an assembled training data frame.