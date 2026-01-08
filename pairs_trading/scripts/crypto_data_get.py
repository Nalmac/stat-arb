import yfinance as yf
tickers = ['BTC-USD', 'ETH-USD']
start_date = "2023-01-01"
end_date = "2026-01-01"

data = yf.download(tickers, start=start_date, end=end_date, group_by="ticker")

btc = data["BTC-USD"].interpolate(method="time")
eth = data["ETH-USD"].interpolate(method="time")

eth.to_csv("data/ETH_historical.csv")
btc.to_csv("data/BTC_historical.csv")