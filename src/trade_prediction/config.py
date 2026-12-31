# Configuration file for trade prediction
SYMBOLES_EURO = ["MC.PA", "ASML.AS", "SAP.DE"]
SYMBOLES_DOLLAR = [
    "AAPL",
    "MSFT",
    "GOOGL",
    "AMZN",
    "TSLA",
    "NVDA",
    "META",
    "NFLX",
    "BABA",
]
SYMBOLES = SYMBOLES_EURO + SYMBOLES_DOLLAR
SYMBOLES_CRYPTO = ["BTC-EUR", "ETH-EUR"]

REFERENCE = "IWDA.AS"
TAUX_EURO_DOLLAR = "EURUSD=X"
PERIODE = "10y"

NOMS_PLACEMENTS = {
    "IWDA.AS": "ETF monde",
    "IEGA.AS": "Obligations d'État",
    "4GLD.DE": "Or",
}
NOMS = {
    **NOMS_PLACEMENTS,
    "MC.PA": "LVMH",
    "ASML.AS": "ASML",
    "SAP.DE": "SAP",
    "AAPL": "Apple",
    "MSFT": "Microsoft",
    "NVDA": "Nvidia",
    "META": "Meta",
    "TSLA": "Tesla",
    "BTC-EUR": "Bitcoin",
    "ETH-EUR": "Ethereum",
    "GOOGL": "Google",
    "AMZN": "Amazon",
    "NFLX": "Netflix",
    "BABA": "Alibaba",
}

DOW_JONES_2017 = [
    "AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DIS", "GE", "GS", "HD",
    "IBM", "INTC", "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "MSFT", "NKE",
    "PFE", "PG", "RTX", "TRV", "UNH", "V", "VZ", "WMT", "XOM",
]