import yfinance as yf
import pandas as pd

def get_ticker(symbol: str):
    """Return a yfinance Ticker object for the given symbol."""
    return yf.Ticker(symbol.strip().upper())

def get_company_overview(symbol: str) -> dict:
    """
    Basic company snapshot: name, sector, industry, market cap, price.
    """
    stock = get_ticker(symbol)
    info = stock.info

    overview = {
        "symbol": symbol.upper(),
        "name": info.get("longName", "N/A"),
        "sector": info.get("sector", "N/A"),
        "industry": info.get("industry", "N/A"),
        "market_cap": info.get("marketCap", "N/A"),
        "current_price": info.get("currentPrice", "N/A"),
        "pe_ratio": info.get("trailingPE"),
        "pb_ratio": info.get("priceToBook"),
        "currency": info.get("currency", "USD"),
    }
    return overview

def get_financial_statements(symbol: str) -> dict:
    """
    Pull annual Income Statement, Balance Sheet, and Cash Flow statement.
    Returns a dict of DataFrames.
    """
    stock = get_ticker(symbol)

    income_stmt = stock.financials
    balance_sheet = stock.balance_sheet
    cash_flow = stock.cashflow

    return {
        "income_statement": income_stmt,
        "balance_sheet": balance_sheet,
        "cash_flow": cash_flow,
    }
    
def get_price_history(symbol: str, period: str = "5y") -> pd.DataFrame:
    """Historical daily price data for charting."""
    stock = get_ticker(symbol)
    hist = stock.history(period=period)
    return hist

def is_valid_ticker(symbol: str) -> bool:
    """Quick check used by the UI before running the full pipeline."""
    stock = get_ticker(symbol)
    info = stock.info
    return bool(info.get("longName") or info.get("shortName"))

