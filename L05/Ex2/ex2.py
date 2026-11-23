lr: LinearRegression = LinearRegression(
    featuresCol="features",
    labelCol="label"
)

lrModel: LinearRegressionModel = lr.fit(assembledTrainingDF)


testPredictions: DataFrame = lrModel.transform(vectorAssembler.transform(testDF))

evaluator = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="rmse"
)

accuracy: float = evaluator.evaluate(testPredictions, {evaluator.metricName: "rmse"})

print("Sample predictions for the training data:")
lrModel.summary.predictions.limit(5).show()

print(f"The RMSE for the model is {accuracy}")
print("Sameple predictions for the test data:")
testPredictions.limit(5).show()

# Full visualization of the linear regression exercise (can be done since there are only limited number of source data points)
# Using matplotlib library to plot the data points and the prediction line
from matplotlib import pyplot

training_data = trainingDF.select("X", "label").collect()
test_data = testDF.select("X", "label").collect()
test_predictions = testPredictions.select("X", "prediction").collect()

pyplot.xlabel("x")
pyplot.ylabel("y")
pyplot.xlim(-1.0, 12.0)
pyplot.ylim(-1.0, 17.0)
pyplot.plot([row[0] for row in training_data], [row[1] for row in training_data], 'bo')
pyplot.plot([row[0] for row in test_data], [row[1] for row in test_data], 'go')
pyplot.plot([row[0] for row in test_predictions], [row[1] for row in test_predictions], 'r-')
pyplot.legend(["training data", "test data", "prediction line"])
pyplot.show()