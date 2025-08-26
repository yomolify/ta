from flask import Flask, json

# Connect to marketstore
import pymarketstore as pymkts

import numpy
import talib

import time

tickers = ['BTC-USDT', 'ADA-USDT', 'ALGO-USDT', 'ATOM-USDT', 'AVAX-USDT', 'BAL-USDT', 'BAND-USDT',
                          'BAT-USDT',
                          'BCH-USDT',
                          'BLZ-USDT', 'BNB-USDT', 'BZRX-USDT', 'COMP-USDT', 'CRV-USDT', 'DASH-USDT', 'DOGE-USDT',
                          'DOT-USDT', 'EGLD-USDT', 'ENJ-USDT', 'EOS-USDT', 'ETC-USDT', 'ETH-USDT', 'FLM-USDT', 'FTM-USDT',
                          'HNT-USDT', 'ICX-USDT', 'IOST-USDT', 'IOTA-USDT', 'KAVA-USDT', 'KNC-USDT', 'LINK-USDT',
                          'LTC-USDT',
                          'MKR-USDT', 'NEO-USDT', 'OMG-USDT', 'ONT-USDT', 'QTUM-USDT', 'REN-USDT', 'RLC-USDT', 'RUNE-USDT',
                          'SNX-USDT',
                          'SOL-USDT', 'SRM-USDT', 'STORJ-USDT', 'SUSHI-USDT', 'SXP-USDT', 'THETA-USDT', 'TRB-USDT',
                          'TRX-USDT',
                          'UNI-USDT', 'VET-USDT', 'WAVES-USDT', 'XLM-USDT', 'XMR-USDT', 'XRP-USDT', 'XTZ-USDT',
                          'YFII-USDT',
                          'YFI-USDT', 'ZEC-USDT', 'ZIL-USDT', 'ZRX-USDT',
                          'TOMO-USDT', 'RSR-USDT', 'NEAR-USDT', 'MATIC-USDT',
                          'AAVE-USDT', 'FIL-USDT', 'KSM-USDT', 'LRC-USDT', 'OCEAN-USDT', 'AXS-USDT', 'ZEN-USDT',
                          'ALPHA-USDT',
                          'CTK-USDT', 'BEL-USDT', 'CVC-USDT', 'DEFI-USDT', 'SKL-USDT', 'GRT-USDT', '1INCH-USDT']

cli = pymkts.Client()
trends = {}

app = Flask(__name__)

for ticker in tickers:
    reply = cli.query(pymkts.Params(f'coinbase_{ticker}', '1H', 'OHLCV', limit=1000))
    ohlc_array = reply.results[0].result[f'coinbase_{ticker}/1H/OHLCV'].array
    closes = []
    for ohlc in ohlc_array:
        closes.append(ohlc[4])

    closes = numpy.array(closes)
    sma20 = talib.SMA(closes, 20)
    sma50 = talib.SMA(closes, 50)
    sma100 = talib.SMA(closes, 100)
    trend = 0
    if sma20[-1] > sma50[-1] > sma100[-1]:
        trend = 1
    if sma20[-1] < sma50[-1] < sma100[-1]:
        trend = -1
    trends[ticker] = {"M5": trend, "H1": trend, "H4": trend, "D1": trend, "W1": trend}
    print(trends)

@app.route('/trends', methods=['GET'])
def get_trends():
    for ticker in tickers:
        reply = cli.query(pymkts.Params(f'binancefutures_{ticker}', '1H', 'OHLCV', limit=1000))
        ohlc_array = reply.results[0].result[f'binancefutures_{ticker}/1H/OHLCV'].array
        closes = []
        for ohlc in ohlc_array:
            closes.append(ohlc[4])

        closes = numpy.array(closes)
        sma20 = talib.SMA(closes, 20)
        sma50 = talib.SMA(closes, 50)
        sma100 = talib.SMA(closes, 100)
        trend = 0
        if sma20[-1] > sma50[-1] > sma100[-1]:
            trend = 1
        if sma20[-1] < sma50[-1] < sma100[-1]:
            trend = -1
        trends[ticker] = {"M5": trend, "H1": trend, "H4": trend, "D1": trend, "W1": trend}
        print(trends)

    return json.dumps(trends)

@app.route('/')
def hello_world():
    return 'Hello World!'


if __name__ == '__main__':
    app.run()
