import os
from datetime import date

SYMBOL_URL = "https://services-dynarep.ddwa.finra.org/public/reporting/v2/data/group/FixedIncomeMarket/name/CorporateAndAgencySecurities"
TRADE_URL = "https://services-dynarep.ddwa.finra.org/public/reporting/v2/data/group/FixedIncomeMarket/name/CorporateAndAgencyTradeHistory"

SYMBOL_FILE = "cusip_to_symbol.csv"
FFI_OUTPUT_FILENAME = "ffi_trades"
OUTPUT_FOLDER = "output"

def get_today_str():
    return date.today().strftime("%Y-%m-%d")

def ensure_output_folder():
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)