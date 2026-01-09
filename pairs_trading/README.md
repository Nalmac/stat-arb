# Pairs trading
The goal in this section of the project is to implement, and backtest, a pairs trading strategy. We start by studying the example of the pair TotalEnergies and Engie, two companies of the european energy market. We then follow with another example from the crypto market : Ethereum and Bitcoin.
After those examples, we devise a more general way to work and optimize this pairs trading strategy, and end with an attempt to identify, among many stocks, which are more likely to yield intersting results with pairs trading

## TotalEnergies and Engie

From the `notebooks/fr_stock_pair.ipynb` notebook, please view the notebook for more details.

The data we use for that part of the project comes from Yahoo Finance. This data hardly supports a cointegration hypothesis between TTE.PA and ENGI.PA over the past years, as shown by this spread chart :
![Spread plot for TTE.PA/ENGI.PA](media/spread_engie.png)

We can tell from the plot that the spread may be roughly stationnary up until 2021, but that hypothesis does not remain true from that point. Clearly, this will affect the performance of the strategy. This is exactly what can be read on the following graph :

![Cumulative returns for the pairs trading strategy on TTE.PA/ENGI.PA](media/image.png)

Relatively good returns until 2021, followed by terrible performance.