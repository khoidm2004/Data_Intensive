# There can be delays with the streaming data frame processing. You can try to adjust these wait times if you want.
waitAfterFirstCopy: int = 10
normalTimeInterval: int = 8

# console-like output for Python stream
def showBatch(batchDF: DataFrame, batchId: int, rows: int = 20) -> None:
    line: str = "-" * 43
    print(f"{line}\nBatch: {batchId}\n{line}")
    batchDF.show(rows)

# additional helper to limit the console-like output to 6 rows
def showBatch6(batchDF: DataFrame, batchId: int) -> None:
    showBatch(batchDF, batchId, 6)

def copyFiles(targetFolder: str) -> None:
    streamingSource: str = "wasbs://shared@tunics320f2026gen2.blob.core.windows.net/exercises/ex5/streaming"
    inputFileList = dbutils.fs.ls(streamingSource)

    for index, csvFile in enumerate(inputFileList):
        inputFilePath: str = csvFile.path
        inputFile: str = inputFilePath.split("/")[-1]
        outputFilePath: str = targetFolder + inputFile

        # copy file from the shared container to the students container
        dbutils.fs.cp(inputFilePath, outputFilePath)
        waitTime: int = waitAfterFirstCopy if index == 0 else normalTimeInterval
        print(f"Copied file {inputFile} ({index + 1}/{len(inputFileList)}) to {outputFilePath} - waiting for {waitTime} seconds")
        time.sleep(waitTime)

# remove all files from myStreamingFolder before starting the streaming query to have a fresh run each time this cell is ran
removeFiles(myStreamingFolder)

# By default, Spark divides the computation for shuffle operations (like groupBy) to 200 partitions
# For small datasets (and not having a large computation cluster) this can create unnecessary overhead.
# In this streaming task this overhead might cause the streaming aggregations to run very slowly.
# The default number of shuffle partitions can be set with the following configuration (in this case to 16):
spark.conf.set("spark.sql.shuffle.partitions", 16)


# start the streaming query with "foreachBatch(showBatch6)" (Python counterpart for the console sink with rows limited to 6)
myStreamingQuery: StreamingQuery = (
    streamingBestDaysDF
    .writeStream
    .foreachBatch(showBatch6)
    .outputMode("complete")
    .start()
)


try:
    # copy the files to the target folder to simulate streaming data
    copyFiles(myStreamingFolder)

    # wait until all copied files have been processed
    myStreamingQuery.processAllAvailable()
finally:
    # always stop the streaming query, even if an error occurs or the cell is cancelled
    myStreamingQuery.stop()

# you might need to scroll down to see all the output