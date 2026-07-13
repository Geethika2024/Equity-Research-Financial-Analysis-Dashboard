# 📊 Equity Research Dashboard

A simple, explainable equity research tool built with Python and Streamlit. Enter a stock ticker and get a company overview, financial statements, key fundamental ratios (with plain-English explanations), trend charts, a two-company comparison, and a rule-based investment summary.

This project is intentionally scoped to be **simple and explainable** — no machine learning, no price prediction, no portfolio optimization. Every number on screen can be explained line-by-line.

---

## 🚀 Features

| Module | Description |
|---|---|
| Company Search | Enter any valid ticker (e.g. `AAPL`, `MSFT`, `TCS.NS`) |
| Company Overview | Name, Sector, Industry, Market Cap, Current Price |
| Financial Statements | Income Statement, Balance Sheet, Cash Flow (via yfinance) |
| Ratio Analysis | ROE, ROA, Current Ratio, Debt-to-Equity, Net Profit Margin, P/E, P/B — each with a value **and** a written interpretation |
| Charts | Revenue Trend, Net Income Trend, Stock Price Chart |
| Comparison | Side-by-side comparison of two companies |
| Investment Insights | Simple rule-based ✔ / ✖ summary (no AI, just if-else logic) |

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** — UI
- **yfinance** — market & financial data
- **Pandas** — data handling
- **Plotly** — charts

---

## 📁 Project Structure

```
Equity-Research-Dashboard/
│
├── app.py                # Streamlit app — main entry point (UI)
├── data_fetch.py          # Module 1–3: ticker search, company overview, financial statements
├── ratio_analysis.py      # Module 4: calculates all 7 ratios with explanations
├── comparison.py          # Module 6: two-company comparison logic
├── insights.py             # Module 7: rule-based investment summary
├── requirements.txt        # Python dependencies
├── README.md
└── assets/                # Images, screenshots, etc.
```

---

## ⚙️ Setup

```bash
# 1. Clone the repo
git clone https://github.com/Geethika2024/Equity-Research-Financial-Analysis-Dashboard.git
cd Equity-Research-Financial-Analysis-Dashboard

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the app (once app.py exists)
streamlit run app.py
```

---

## 🧩 Module Contract (for contributors)

These are the core function signatures already built. Anything built on top (charts, comparison, insights, UI) should use these as-is rather than re-fetching data independently.

### `data_fetch.py`

```python
get_company_overview(symbol: str) -> dict
# Returns: {
#   "symbol", "name", "sector", "industry", "market_cap",
#   "current_price", "currency", "pe_ratio", "pb_ratio"
# }

get_financial_statements(symbol: str) -> dict
# Returns: {
#   "income_statement": pd.DataFrame,
#   "balance_sheet": pd.DataFrame,
#   "cash_flow": pd.DataFrame
# }

get_price_history(symbol: str, period: str = "5y") -> pd.DataFrame
# Returns: daily OHLCV price data

is_valid_ticker(symbol: str) -> bool
# Quick check before running the full pipeline
```

### `ratio_analysis.py`

```python
calculate_all_ratios(overview: dict, statements: dict) -> dict
# Returns: {
#   "ROE": {"value": float, "label": str, "explanation": str},
#   "ROA": {...},
#   "Current Ratio": {...},
#   "Debt-to-Equity": {...},
#   "Net Profit Margin": {...},
#   "P/E": {...},
#   "P/B": {...},
# }
```

Every ratio dict has the same shape: `value` (raw number, for charts/comparisons), `label` (formatted for display), `explanation` (plain-English interpretation, currency-aware using `$` or `₹` based on the company's listing).

---

## 📌 Project Scope

**In scope:**
- Company search, overview, financial statements
- 7 fundamental ratios with explanations
- Revenue / Net Income / Price trend charts
- Two-company comparison
- Simple rule-based investment insights

**Explicitly out of scope** (by design, not oversight):
- ❌ AI chatbot / LLM-based analysis
- ❌ Stock price prediction (LSTM, etc.)
- ❌ Monte Carlo simulation
- ❌ Portfolio optimization

This project favors depth of understanding over breadth of features — every ratio and every insight rule can be explained and defended, rather than treated as a black box.

---

## 🗺️ Build Phases

- [x] **Phase 1** — Company Search, Overview, Financial Statements
- [x] **Phase 2** — Ratio Analysis (ROE, ROA, P/E, P/B, D/E, Current Ratio, Net Profit Margin)
- [ ] **Phase 3** — Charts (Revenue Trend, Net Income Trend, Stock Price)
- [ ] **Phase 4** — Comparison (two companies side by side)
- [ ] **Phase 5** — Investment Insights (rule-based summary)

---

## 📄 License

This project is for educational and portfolio purposes.
