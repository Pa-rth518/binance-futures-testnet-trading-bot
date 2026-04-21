## Binance USDT-M Futures Testnet Trading Bot

This project is a minimal, production-quality Python 3 application for placing
orders on the **Binance USDT-M Futures Testnet** using the `python-binance`
library. It focuses on correctness, structure, logging, and error handling,
and intentionally does **not** implement any trading strategy or indicators.

---

### Project Structure

```text
trading_bot/
  bot/
    __init__.py
    client.py        # Binance Futures client wrapper
    orders.py        # Order placement logic
    validators.py    # CLI input validation
    logging_config.py
  cli.py             # CLI entry point
  requirements.txt
  README.md
  logs/              # Log files (created automatically if missing)
```

---

### Prerequisites

- Python 3.9+
- A **Binance Futures Testnet** account for USDT-M futures.
- Generated **API key** and **secret** for the testnet account.

You can register and manage testnet credentials from the official Binance
Futures Testnet website (USDT-M).

---

### Environment Variables

The application reads API credentials from environment variables:

- `API_KEY`
- `API_SECRET`

On Windows PowerShell:

```powershell
$env:API_KEY="your_testnet_api_key"
$env:API_SECRET="your_testnet_api_secret"
```

On Unix-like systems (bash/zsh):

```bash
export API_KEY="your_testnet_api_key"
export API_SECRET="your_testnet_api_secret"
```

> **Important:** Never commit real API keys or secrets to source control.

---

### Installation

From the `trading_bot` directory:

```bash
python -m venv .venv
source .venv/bin/activate      # On Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

The `logs/` directory is expected by the application. It will be created
automatically if it does not exist.

---

### Running the CLI

All commands below are assumed to be run from inside the `trading_bot`
directory (where `cli.py` resides).

General usage:

```bash
python cli.py --symbol SYMBOL --side SIDE --type TYPE --quantity QTY [--price PRICE]
```

Arguments:

- `--symbol` – Trading pair symbol, must end with `USDT` (e.g., `BTCUSDT`).
- `--side` – `BUY` or `SELL`.
- `--type` – `MARKET` or `LIMIT`.
- `--quantity` – Positive number.
- `--price` – Required **only** for `LIMIT` orders; must **not** be provided for `MARKET` orders.

---

### Examples

#### MARKET Order Example

Place a market buy order on `BTCUSDT`:

```bash
python cli.py ^
  --symbol BTCUSDT ^
  --side BUY ^
  --type MARKET ^
  --quantity 0.001
```

On Unix-like shells:

```bash
python cli.py \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.001
```

#### LIMIT Order Example

Place a limit sell order on `BTCUSDT`:

```bash
python cli.py ^
  --symbol BTCUSDT ^
  --side SELL ^
  --type LIMIT ^
  --quantity 0.001 ^
  --price 55000
```

On Unix-like shells:

```bash
python cli.py \
  --symbol BTCUSDT \
  --side SELL \
  --type LIMIT \
  --quantity 0.001 \
  --price 55000
```

The CLI will:

- Validate input parameters.
- Print a clear order request summary.
- Place the order on the Binance USDT-M Futures Testnet.
- Print normalized order response details and success/failure information.

---

### Logging

Logging is configured via `bot/logging_config.py` to:

- Write logs to `logs/bot.log`.
- Output logs to the console.
- Include timestamp, logger name, level, and message.

The following are logged:

- API request payloads.
- Raw API responses.
- Errors and exceptions (with stack traces where appropriate).

---

### Submission-Ready Log Evidence

For the application task deliverables, generate and keep logs from:

- one MARKET order
- one LIMIT order

From PowerShell, you can capture separate console transcripts like this:

```powershell
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 `
  2>&1 | Tee-Object -FilePath logs/market_order_output.log

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 55000 `
  2>&1 | Tee-Object -FilePath logs/limit_order_output.log
```

Also include the consolidated application log file:

- `logs/bot.log`

This gives reviewers both:

- CLI output (request summary, response details, success/failure)
- internal request/response/error logs

You can also run the helper script to generate both outputs in one go:

```powershell
.\generate_submission_logs.ps1
```

---

### Output Screenshots

Add screenshots here before submission (recommended):

#### 1) MARKET Order CLI Output

Paste image below:

![MARKET order output screenshot](./market_order_output.log.png)

#### 2) LIMIT Order CLI Output

Paste image below:

![LIMIT order output screenshot](./limit_order_output.log.png)

#### 3) Log File Evidence (`logs/bot.log`)

Paste image below:

![bot.log screenshot](./bot.log.png)

> If you do not want broken image icons before adding screenshots, create these
> image files in the `logs/` folder with the same names used above.

---

### GitHub Submission Checklist

Before publishing, confirm:

- `README.md` includes setup, run examples, and assumptions.
- `requirements.txt` is present.
- Source code includes CLI layer and client/API layer.
- Evidence logs exist:
  - `logs/market_order_output.log`
  - `logs/limit_order_output.log`
  - `logs/bot.log`
- `.env` is **not** committed (it is ignored by `.gitignore`).

---

### Assumptions

- **USDT-M Futures only**: This bot targets the Binance USDT-margined
  futures **testnet** endpoint:
  `https://testnet.binancefuture.com`.
- **Testnet-only usage**: This code is intended for testing and development
  against the Binance Futures Testnet, not for direct use with mainnet
  (production) trading without careful review and adaptation.
- **No strategy logic**: The bot does **not** implement any trading strategy,
  indicators, or ML logic. It is purely an order placement and plumbing
  layer.

