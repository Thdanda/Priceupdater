import json, datetime
import yfinance as yf

SYMBOLS = ['AAPL', 'MSFT', 'NVDA', 'GOOGL', 'AMZN', 'META', 'TSLA', 'AVGO', 'BRK-B', 'JPM', 'V', 'WMT', 'LLY', 'NFLX', 'COST']

quotes = {}
for s in SYMBOLS:
    try:
        c = yf.Ticker(s).history(period="5d")["Close"].dropna()
        price, prev = float(c.iloc[-1]), float(c.iloc[-2])
        quotes[s] = {"price": round(price, 2), "change": round((price / prev - 1) * 100, 2)}
    except Exception as e:
        print(s, "failed:", e)

if not quotes:
    raise SystemExit("No prices fetched; keeping the old file.")

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
with open("prices.json", "w") as f:
    json.dump({"updated": now, "quotes": quotes}, f)
