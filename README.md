# 🥇 Gold Trading Expert

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-MT5-orange)
![Instrument](https://img.shields.io/badge/instrument-XAUUSD-gold)
![AI](https://img.shields.io/badge/AI-ChatGPT-black)

An AI-powered gold trading skill for ChatGPT,
optimized for MetaTrader 5 and Exness.

## Features

- XAUUSD technical analysis
- Smart Money Concepts (SMC)
- ICT trading concepts
- Multi-timeframe analysis
- Conditional Buy, Sell and No Trade scenarios
- Adaptive risk management
- Position and lot-size calculation
- Economic news analysis
- Trading journal review
- Historical strategy evaluation

## Trading Configuration

| Parameter | Default |
|---|---|
| Instrument | XAUUSD |
| Platform | MetaTrader 5 |
| Broker | Exness |
| Mode | Manual Trading |
| Strategy | Hybrid SMC + ICT + Indicators |
| Timeframes | M5, M15, H1, H4 |
| Default Risk | 1% |
| Maximum Risk | 3% |
| Maximum Daily Loss | 3% |

## Supported Indicators

- EMA 20 and EMA 50
- RSI (14)
- MACD (12, 26, 9)
- ADX (14)
- ATR (14)

## Installation

1. Download skill.zip from GitHub Releases.
2. Open https://chatgpt.com/skills
3. Upload the skill ZIP if supported by your account.
4. Enable Gold Trading Expert.
5. Start analyzing XAUUSD.

## Example Prompts

- Analyze my XAUUSD MT5 screenshot.
- Identify potential gold trading setups.
- Calculate my position size.
- Review my trading history.
- Check economic news affecting gold.

## Repository Structure

    gold-trading-expert/
    ├── SKILL.md
    ├── agents/
    ├── references/
    ├── scripts/
    ├── LICENSE
    └── README.md

## Data Sources

- MT5 screenshots
- Historical OHLC CSV files
- Trading reports
- Public market data
- Economic news

## Limitations

This skill does not execute trades or connect
directly to broker accounts. Its strategy has
not been independently validated for profitability.

## Disclaimer

This project is for educational and analytical
purposes only. Trading involves substantial risk.
Always test strategies on a demo account.

## Acknowledgements

Inspired by open-source trading agent workflows.
See references/sources.md for source attribution.

## License

MIT License.

## Author

Developed by minzhool with assistance from ChatGPT.
