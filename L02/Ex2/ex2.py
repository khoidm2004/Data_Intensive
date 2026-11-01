lowestTemp: float = weatherDF.agg(F.min("temperature_min")).first()[0]
highestTemp: float = weatherDF.agg(F.max("temperature_max")).first()[0]
averageTemp: float = weatherDF.agg(F.avg("temperature_avg")).first()[0]

print(f"The lowest temperature is {lowestTemp}")
print(f"The highest temperature is {highestTemp}")
print(f"The average temperature is {averageTemp}")