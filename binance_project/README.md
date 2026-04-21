# Simplified Trading Bot (Binance Futures Testnet + Simulation)

## Project Overview

This project is a Python-based trading bot designed to place orders on Binance Futures (USDT-M).  
It supports Market, Limit, and Stop-Limit orders with both LIVE and SIMULATION modes.

The application is built with a modular structure and includes:
- CLI-based interaction
- Optional UI using Streamlit
- Logging and error handling
- Input validation

---

## Features

### Core Features
- Place MARKET orders
- Place LIMIT orders
- Place STOP-LIMIT orders
- Supports both BUY and SELL
- CLI-based user input using argparse
- Structured code with separation of concerns

### Simulation Mode
Due to restrictions in accessing Binance Futures Testnet API keys (KYC requirements in some regions),  
a Simulation Mode has been implemented.

Simulation Mode:
- Mimics real Binance API responses
- Generates realistic order data
- Supports all order types
- Logs all actions

### Live Mode
- Connects to Binance Futures Testnet
- Requires valid API Key and Secret
- Falls back to simulation if connection fails

---

## Project Structure

trading_bot/

├── bot/  
│   ├── client.py  
│   ├── orders.py  
│   ├── simulator.py  
│   ├── validators.py  
│   ├── logging_config.py  

├── cli.py  
├── ui.py  
├── .env  
├── requirements.txt  
├── README.md  
└── logs/  

---

## Installation

### 1. Clone or Download Project

git clone <your-repo-link>  
cd trading_bot  

---

### 2. Create Virtual Environment (Recommended)

python -m venv .venv  

Activate (Windows):

.\.venv\Scripts\Activate  

---

### 3. Install Dependencies

pip install -r requirements.txt  

---

## API Setup (Optional for Live Mode)

Create a `.env` file in root:

API_KEY=your_testnet_key  
API_SECRET=your_testnet_secret  

Note:
- Binance Testnet may require KYC in some regions  
- If API keys are unavailable, use Simulation Mode  

---

## How to Run (CLI)

### Simulation Mode (Default)

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01  

---

### Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000  

---

### Stop-Limit Order

python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.01 --price 59000 --stop_price 60000  

---

### Live Mode

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01 --mode live  

---

## How to Run UI (Streamlit)

streamlit run ui.py  

UI Features:
- Interactive form inputs  
- Order type selection  
- Mode selection (test/live)  
- Displays order results  

---

## Logging

All logs are stored in:

logs/trading.log  

Logs include:
- API requests  
- Responses  
- Errors  

---

## Error Handling

The application handles:
- Invalid user inputs  
- API failures  
- Network issues  
- Missing parameters  

---

## Design Approach

The project follows a modular structure:

- Client Layer handles API connection  
- Order Layer handles trading logic  
- Validation Layer ensures correct inputs  
- Interface Layer includes CLI and UI  

This design improves readability, maintainability, and scalability.

---

## Bonus Implementations

- Stop-Limit Order support  
- Simulation Mode (fallback system)  
- Streamlit UI  
- Logging system  

---

## Assumptions

- User provides correct symbol format (e.g., BTCUSDT)  
- Quantity follows Binance rules in live mode  
- Simulation mode is used if API is unavailable  

---

## Future Improvements

- Trade history tracking  
- Portfolio analysis  
- Strategy-based trading (RSI, Moving Average)  
- Real-time price integration  
- Advanced UI dashboard  

---

## Author

Developed as part of a trading bot application task.  
Focused on simplicity, clarity, and extensibility.