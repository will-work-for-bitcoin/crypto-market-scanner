# Crypto Market Scanner

Real-time cryptocurrency market analysis tool that fetches live data from CoinGecko API.

## Features
- Top gainers/losers detection
- Volume anomaly detection
- Market cap rankings
- Price change alerts
- Comprehensive market overview
- Clean, readable output formatting

## Usage
```bash
python3 scanner.py        # Scan top 50 coins
python3 scanner.py 100     # Scan top 100 coins
```

## Example Output
```
======================================================================
CRYPTO MARKET SCANNER
Updated: 2026-05-24 13:04:20
======================================================================

Total Market Cap (top 20): $2434.83B
24h Volume: $104.77B

📈 TOP GAINERS (24h):
  HYPE: $63.47 (+10.20%)
  ZEC: $673.58 (+11.74%)

🏆 TOP 10 BY MARKET CAP:
   1. BTC      $   76,602.00  🟢 +1.59%
   2. ETH      $    2,101.65  🟢 +2.09%
   3. USDT     $        1.00  🔴 -0.01%
   4. BNB      $      656.25  🟢 +1.44%
   5. XRP      $        1.35  🟢 +1.04%
   6. USDC     $        1.00  🔴 -0.01%
   7. SOL      $       85.59  🟢 +1.79%
   8. TRX      $        0.37  🟢 +1.66%
   9. FIGR_HELOC $        1.03  🟢 +1.06%
  10. DOGE     $        0.10  🟢 +1.15%

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
```

## API
Uses CoinGecko's free public API (no API key required)

## Support
If this tool helps you, feel free to donate:
**BTC:** `1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9`

## License
MIT
