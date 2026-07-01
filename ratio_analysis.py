import pandas as pd

def _safe_get(df: pd.DataFrame, row_names, col):
    """Try several possible row labels since yfinance naming isn't always consistent."""
    if df is None or df.empty:
        return None
    for name in row_names:
        if name in df.index:
            try:
                val = df.loc[name, col]
                if pd.isna(val):
                    continue
                return float(val)
            except Exception:
                continue
    return None

def _currency_symbol(overview: dict) -> str:
    currency = overview.get("currency", "USD")
    return "₹" if currency == "INR" else "$"

def calculate_roe(income_stmt: pd.DataFrame, balance_sheet: pd.DataFrame, overview: dict) -> dict:
    """
    ROE = Net Income / Total Shareholder Equity
    """
    symbol = _currency_symbol(overview) 
    latest_income_col = income_stmt.columns[0]
    latest_balance_col = balance_sheet.columns[0]

    net_income = _safe_get(income_stmt, ["Net Income", "Net Income Common Stockholders"], latest_income_col)
    total_equity = _safe_get(balance_sheet, ["Total Stockholder Equity", "Stockholders Equity",
                                        "Common Stock Equity"], latest_balance_col)

    if net_income is None or not total_equity:
        return {"value": None, "label": "N/A", "explanation": "ROE could not be calculated — missing data."}

    roe = net_income / total_equity

    if roe > 0.15:
        comment = "This reflects strong capital efficiency."
    else:
        comment = "This is a moderate to weak return on shareholder capital."

    return {
        "value": roe,
        "label": f"{roe*100:.2f}%",
        "explanation": f"ROE ({roe*100:.2f}%): The company generates {symbol}{roe:.2f} of profit for every {symbol}1 of shareholder equity. {comment}"
    }
    
    
def calculate_roa(income_stmt: pd.DataFrame, balance_sheet: pd.DataFrame, overview: dict) -> dict:
    """
    ROA = Net Income / Total Assets
    """
    symbol = _currency_symbol(overview) 
    latest_income_col = income_stmt.columns[0]
    latest_balance_col = balance_sheet.columns[0]

    net_income = _safe_get(income_stmt, ["Net Income", "Net Income Common Stockholders"], latest_income_col)
    total_assets = _safe_get(balance_sheet, ["Total Assets"], latest_balance_col)

    if net_income is None or not total_assets:
        return {"value": None, "label": "N/A", "explanation": "ROA could not be calculated — missing data."}

    roa = net_income / total_assets

    if roa > 0.05:
        comment = "This shows efficient use of assets to generate earnings."
    else:
        comment = "This suggests assets aren't being used very efficiently to generate profit."

    return {
        "value": roa,
        "label": f"{roa*100:.2f}%",
        "explanation": f"ROA ({roa*100:.2f}%): The company generates {symbol}{roa:.2f} of profit for every {symbol}1 of total assets. {comment}"
    }
    
    
def calculate_current_ratio(balance_sheet: pd.DataFrame, overview: dict) -> dict:
    """
    Current Ratio = Current Assets / Current Liabilities
    """
    symbol = _currency_symbol(overview) 
    latest_col = balance_sheet.columns[0]

    current_assets = _safe_get(balance_sheet, ["Total Current Assets", "Current Assets"], latest_col)
    current_liabilities = _safe_get(balance_sheet, ["Total Current Liabilities", "Current Liabilities"], latest_col)

    if current_assets is None or not current_liabilities:
        return {"value": None, "label": "N/A", "explanation": "Current Ratio could not be calculated — missing data."}

    ratio = current_assets / current_liabilities

    if ratio >= 1.5:
        comment = "This indicates a comfortable ability to cover short-term obligations."
    elif ratio >= 1:
        comment = "This is an adequate position to cover short-term obligations."
    else:
        comment = "This may signal potential short-term liquidity stress."

    return {
        "value": ratio,
        "label": f"{ratio:.2f}",
        "explanation": f"Current Ratio ({ratio:.2f}): The company has {symbol}{ratio:.2f} in current assets for every {symbol}1 of current liabilities. {comment}"
    }
    
    
def calculate_debt_to_equity(balance_sheet: pd.DataFrame, overview: dict) -> dict:
    """
    Debt-to-Equity = Total Liabilities / Total Shareholder Equity
    """
    symbol = _currency_symbol(overview) 
    latest_col = balance_sheet.columns[0]

    total_liabilities = _safe_get(balance_sheet, ["Total Liab", "Total Liabilities Net Minority Interest"], latest_col)
    total_equity = _safe_get(balance_sheet, ["Total Stockholder Equity", "Stockholders Equity",
                                            "Common Stock Equity"], latest_col)

    if total_liabilities is None or not total_equity:
        return {"value": None, "label": "N/A", "explanation": "Debt-to-Equity could not be calculated — missing data."}

    de_ratio = total_liabilities / total_equity

    if de_ratio < 1:
        comment = "This is a conservative, low-leverage capital structure."
    else:
        comment = "This indicates the company relies significantly more on debt than equity financing."

    return {
        "value": de_ratio,
        "label": f"{de_ratio:.2f}",
        "explanation": f"Debt-to-Equity ({de_ratio:.2f}): For every {symbol}1 of shareholder equity, the company carries {symbol}{de_ratio:.2f} in liabilities. {comment}"
    }
    
    
def calculate_net_profit_margin(income_stmt: pd.DataFrame, overview: dict) -> dict:
    """
    Net Profit Margin = Net Income / Total Revenue
    """
    symbol = _currency_symbol(overview) 
    latest_col = income_stmt.columns[0]

    net_income = _safe_get(income_stmt, ["Net Income", "Net Income Common Stockholders"], latest_col)
    total_revenue = _safe_get(income_stmt, ["Total Revenue"], latest_col)

    if net_income is None or not total_revenue:
        return {"value": None, "label": "N/A", "explanation": "Net Profit Margin could not be calculated — missing data."}

    npm = net_income / total_revenue

    if npm > 0.15:
        comment = "This reflects strong overall profitability and cost control."
    else:
        comment = "This reflects thinner margins, meaning costs consume most of revenue."

    return {
        "value": npm,
        "label": f"{npm*100:.2f}%",
        "explanation": f"Net Profit Margin ({npm*100:.2f}%): The company keeps {symbol}{npm:.2f} as profit out of every {symbol}1 of revenue earned. {comment}"
    }
    
    
def calculate_pe_ratio(overview: dict) -> dict:
    """
    P/E Ratio — pulled directly from yfinance's live data (trailingPE).
    """
    symbol = _currency_symbol(overview) 
    pe = overview.get("pe_ratio")

    if not pe:
        return {"value": None, "label": "N/A", "explanation": "P/E ratio not available for this stock."}

    if pe > 25:
        comment = "This is a relatively high valuation, implying the market expects strong future growth."
    elif pe > 15:
        comment = "This is a moderate valuation relative to earnings."
    else:
        comment = "This is a relatively low valuation, which could mean the stock is undervalued or growth expectations are muted."

    return {
        "value": pe,
        "label": f"{pe:.2f}",
        "explanation": f"P/E Ratio ({pe:.2f}): Investors are paying {symbol}{pe:.2f} for every {symbol}1 of the company's annual earnings. {comment}"
    }


def calculate_pb_ratio(overview: dict) -> dict:
    """
    P/B Ratio — pulled directly from yfinance's live data (priceToBook).
    """
    symbol = _currency_symbol(overview) 
    pb = overview.get("pb_ratio")

    if not pb:
        return {"value": None, "label": "N/A", "explanation": "P/B ratio not available for this stock."}

    if pb > 3:
        comment = "This premium suggests the market values the company's growth prospects well above its accounting book value."
    elif pb > 1:
        comment = "This is a reasonable valuation relative to the company's net asset base."
    else:
        comment = "The stock trades below its book value, which can indicate undervaluation or underlying business concerns."

    return {
        "value": pb,
        "label": f"{pb:.2f}",
        "explanation": f"P/B Ratio ({pb:.2f}): The stock trades at {symbol}{pb:.2f} for every {symbol}1 of book value (net assets). {comment}"
    }
    
def calculate_all_ratios(overview: dict, statements: dict) -> dict:
    """
    Runs all 7 ratio calculations and returns them together.
    """
    income_stmt = statements.get("income_statement")
    balance_sheet = statements.get("balance_sheet")

    ratios = {
    "ROE": calculate_roe(income_stmt, balance_sheet, overview),
    "ROA": calculate_roa(income_stmt, balance_sheet, overview),
    "Current Ratio": calculate_current_ratio(balance_sheet, overview),
    "Debt-to-Equity": calculate_debt_to_equity(balance_sheet, overview),
    "Net Profit Margin": calculate_net_profit_margin(income_stmt, overview),
    "P/E": calculate_pe_ratio(overview),
    "P/B": calculate_pb_ratio(overview),
}

    return ratios


if __name__ == "__main__":
    from data_fetch import get_company_overview, get_financial_statements

    overview = get_company_overview("AAPL")
    statements = get_financial_statements("AAPL")

    all_ratios = calculate_all_ratios(overview, statements)

    for name, data in all_ratios.items():
        print(f"\n{name}: {data['label']}")
        print(data['explanation'])