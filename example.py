#!/usr/bin/env python3
"""
Example usage of the Crypto Market Scanner
"""
from scanner import fetch_market_data, find_top_gainers, find_top_losers, display_report

if __name__ == "__main__":
    print("Fetching market data...")
    coins = fetch_market_data(30)  # Get top 30 coins
    print("Generating report...")
    display_report(coins)
