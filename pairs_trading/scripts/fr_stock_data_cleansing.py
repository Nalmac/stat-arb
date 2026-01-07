import pandas as pd

# Grabbing the untreated data
total = pd.read_csv("data/TTE_historical.csv", index_col=0, parse_dates=True)
engie=pd.read_csv("data/ENGI_historical.csv", index_col=0, parse_dates=True)

"""
We use linear interpolation to replace NaN values. This way, we can ensure that the trends are preserved while
avoiding any offset between the two series.

"""
total_clean = total.interpolate(method="time")
engie_clean = engie.interpolate(method="time")

# And finally, saving
total_clean.to_csv("data/TTE_historical_clean.csv")
engie_clean.to_csv("data/ENGI_historical_clean.csv")