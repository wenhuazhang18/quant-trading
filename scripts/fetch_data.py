#!/usr/bin/env python3
"""Fetch historical data for the configured stock pool."""

import sys
sys.path.insert(0, ".")

from data.fetcher import fetch_daily, save_data

STOCKS = ["000001", "000333", "000858"]  # 平安银行, 美的, 五粮液

if __name__ == "__main__":
    for code in STOCKS:
        df = fetch_daily(code, start_date="20240101")
        if not df.empty:
            save_data(df, code)
            print(f"{code}: {len(df)} rows")
