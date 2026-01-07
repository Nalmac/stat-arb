import yfinance as yf
import pandas as pd

tickers = ["TTE.PA", "ENGI.PA"] #We will be using data from the Paris Stock Exchange (Euronext)

#And working over the past 10 years
start_date = "2016-01-01"
end_date = "2026-01-01"

#Now getting all the data from Yahoo
stocks_data = yf.download(tickers, start=start_date, end=end_date, group_by="ticker")

#We then print the first lines of it, just to be sure
print(stocks_data["TTE.PA"].head())
print(stocks_data["ENGI.PA"].head())

#And save everything into the data directory
stocks_data["TTE.PA"].to_csv("data/TTE_historical.csv")
stocks_data["ENGI.PA"].to_csv("data/ENGI_historical.csv")