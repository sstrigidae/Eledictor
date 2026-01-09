# Create a dataset containing the basic country information
import pandas as pd

# Read the countries dataset
counries_df = pd.read_csv("../data/raw/countries_codes_and_coordinates.csv").replace('"','', regex=True)

# Drop geographical coordinates
data = counries_df.drop(["Alpha-2 code", "Latitude (average)", "Longitude (average)"], axis=1)
data.rename(columns={'Alpha-3 code':'ISO code'}, inplace=True)

# Read and select countries continents
continents_df = pd.read_csv("../data/raw/continents-according-to-our-world-in-data.csv")
continents_df = continents_df[["Code", "World regions according to OWID"]]

# Clean the keys by stripping all leading/trailing whitespace
data['ISO code'] = data['ISO code'].str.strip()
continents_df['Code'] = continents_df['Code'].str.strip()

# Append continents to the countries dataset
# dropna() drops countries with little data on them (not corresponding ISO code in two datasets)
data = data.merge(continents_df, how="left", left_on="ISO code", right_on="Code").dropna().drop(columns=['Code'])
data.rename(columns={"World regions according to OWID":"Region"}, inplace=True)

# Save to file
data.to_pickle("../data/countries.pkl")


