metadataDF: DataFrame = cityDF.join(
    countryDF,
    on=["iso2", "iso3"],
    how="left"
).select("station_id", "city_name", "country", "capital", "region")

fullDF: DataFrame = weatherDF.join(metadataDF, on="station_id", how="left")

print(f"Number of rows in the metadata DataFrame: {metadataDF.count()}")
print("The first 7 rows in the metadata DataFrame:")
metadataDF.limit(7).show(truncate=False)

print(f"Number of rows in the full DataFrame: {fullDF.count()}")
print("The first 7 rows in the full DataFrame:")
fullDF.limit(7).show(truncate=False)