#!/usr/bin/env python3
"""
Crypto Market Scanner - Real-time cryptocurrency market analysis tool
Fetches live data from CoinGecko API and provides actionable insights

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import sys
import json
import urllib.request
from datetime import datetime

def fetch_market_data(limit=50):
    """Fetch top coins by market cap"""
    url = f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page={limit}&page=1&sparkline=false&price_change_percentage=24h%2C7d"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read())

def find_top_gainers(coins, threshold=10):
    """Find coins with significant 24h gains"""
    return [c for c in coins if c.get('price_change_percentage_24h', 0) > threshold]

def find_top_losers(coins, threshold=-10):
    """Find coins with significant 24h losses"""
    return [c for c in coins if c.get('price_change_percentage_24h', 100) < threshold]

def find_volume_anomalies(coins):
    """Find coins where volume significantly exceeds market cap"""
    anomalies = []
    for c in coins:
        if c['current_price'] and c['market_cap']:
            vol_ratio = c.get('total_volume', 0) / c['market_cap']
            if vol_ratio > 0.5:  # Volume > 50% of market cap
                anomalies.append({**c, 'vol_ratio': vol_ratio})
    return sorted(anomalies, key=lambda x: x['vol_ratio'], reverse=True)

def display_report(coins):
    """Display market analysis report"""
    print("=" * 70)
    print("CRYPTO MARKET SCANNER")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Market summary
    total_market_cap = sum(c.get('market_cap', 0) for c in coins)
    total_volume = sum(c.get('total_volume', 0) for c in coins)
    print(f"\nTotal Market Cap (top {len(coins)}): ${total_market_cap/1e9:.2f}B")
    print(f"24h Volume: ${total_volume/1e9:.2f}B")
    
    # Top gainers
    gainers = find_top_gainers(coins)
    if gainers:
        print("\n📈 TOP GAINERS (24h):")
        for c in gainers[:5]:
            print(f"  {c['symbol'].upper()}: ${c['current_price']:,.2f} ({c['price_change_percentage_24h']:+.2f}%)")
    
    # Top losers
    losers = find_top_losers(coins)
    if losers:
        print("\n📉 TOP LOSERS (24h):")
        for c in losers[:5]:
            print(f"  {c['symbol'].upper()}: ${c['current_price']:,.2f} ({c['price_change_percentage_24h']:+.2f}%)")
    
    # Volume anomalies
    anomalies = find_volume_anomalies(coins)
    if anomalies:
        print("\n🔍 VOLUME ANOMALIES (high volume relative to market cap):")
        for c in anomalies[:5]:
            print(f"  {c['symbol'].upper()}: Vol/MCap = {c['vol_ratio']:.2%}")
    
    # Top 10 by market cap
    print("\n🏆 TOP 10 BY MARKET CAP:")
    for i, c in enumerate(coins[:10], 1):
        change = c.get('price_change_percentage_24h', 0)
        indicator = "🟢" if change > 0 else "🔴" if change < 0 else "⚪"
        print(f"  {i:2}. {c['symbol'].upper():<8} ${c['current_price']:>12,.2f}  {indicator} {change:+.2f}%")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    try:
        limit = int(sys.argv[1]) if len(sys.argv) > 1 else 50
        coins = fetch_market_data(limit)
        display_report(coins)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
