#Run "pip install yfinance" in a terminal

import yfinance as yf

tickers = ["RBLX", "MBG.DE", "HOOD", "NVDA", "NFLX", "BYD", "BMO", "NKE", "CHI.NZ", "DIS"]

for i in range(0, 10):
    stock = yf.Ticker(tickers[i])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    
    print(info["longName"])
    print(info["website"])
    print(tickers[i] + " Current Price:", current_price)

    