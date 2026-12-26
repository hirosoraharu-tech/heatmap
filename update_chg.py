import json
from datetime import datetime, timezone, timedelta
import yfinance as yf

CODES = [
    "8035", "6857", "6146", "6920", "6501", "285A",
    "186A", "9348", "5595", "290A", "7011", "7013",
    "9984", "2160",
]

JST = timezone(timedelta(hours=9))
rates = {}

for code in CODES:
    symbol = f"{code}.T"
    try:
        hist = yf.Ticker(symbol).history(period="5d", auto_adjust=False)
        closes = hist["Close"].dropna()
        if len(closes) >= 2:
            prev_close = float(closes.iloc[-2])
            last_close = float(closes.iloc[-1])
            if prev_close != 0:
                pct = round((last_close - prev_close) / prev_close * 100, 2)
                rates[code] = pct
    except Exception as e:
        print(f"skip {symbol}: {e}")

payload = {
    "updated_at": datetime.now(JST).strftime("%Y-%m-%d %H:%M JST"),
    "rates": rates,
}

with open("chg.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)

print(f"wrote {len(rates)} symbols to chg.json")
