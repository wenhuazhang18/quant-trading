"""Tests for data fetcher."""

from data.fetcher import fetch_daily


def test_fetch_daily():
    df = fetch_daily("000001", start_date="20250101")
    assert not df.empty
    assert "close" in df.columns
    assert "date" in df.columns
    print(f"Fetched {len(df)} rows for 000001")
