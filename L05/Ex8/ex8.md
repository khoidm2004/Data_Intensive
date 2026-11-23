## Task 8 - Theory questions

Using your own words, answer the following questions:

- The first coding tasks in this exercise related to linear regression and using Spark's machine learning library.
    1. Did you understand the basic procedure on how to utilize Spark's ML library? And how familiar were you with ML concepts before the exercise?
    2. How would you describe the required steps in training a model and getting predictions for new values when using Spark?
    - If you are new to machine learning concepts, just answer based on what you understood from this exercise. No extensive machine learning knowledge will be required.
- The last coding tasks in this exercise related to streaming data.
    3. What are the differences between processing static data and processing streaming data?
    4. Using Spark, are there any limitations with processing streaming data compared to static data? If there are, give some examples.

Extensive answers are not required here.<br>
If your answers do not fit into one screen, you have likely written more than what was expected.

1. I got the basic idea of how linear regression is implemented, and it looks familiar too. I don't work directly with ML, but I can at least understand what the model is trying to do. However, there are terms related to the model's evaluation metrics that I don't fully understand yet, so I think I need to research them more.
2. Basically, the codebase splits the data into 80% training and 20% testing, assembles the input columns into a feature vector, sets the feature and label columns, trains the model on the training set, and then evaluates it by running the test set through the trained model.
3. Static data is processed once as a complete, bounded dataset, while streaming data is processed continuously as an unbounded flow, with results that keep updating as new data arrives.
4. Yes, there are some limitations. For example, in the exercises 6 and 7, I noticed that with streaming data we can't just call show() on the result, and instead we have to create a streaming query with writeStream and start it. We also had to choose an output mode, and in update mode we couldn't sort the results like we did with static data. I also learned that some things, like the AvailableNow trigger, didn't work in our setup. I only just started with Spark, so I'm not aware of all the limitations, but these are the ones I came across.