import os
import pandas as pd, json, time, requests
from datetime import datetime
from config import SYMBOL_FILE, TRADE_URL, FFI_OUTPUT_FILENAME

from config import ensure_output_folder, OUTPUT_FOLDER



def download_trades(xsrf_token, date_str, progress_callback=None):
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "origin": "https://www.finra.org",
        "referer": "https://www.finra.org/",
        "x-xsrf-token": xsrf_token,
        "user-agent": "Mozilla/5.0"
    }
    cookies = {"XSRF-TOKEN": xsrf_token}

    symbol_df = pd.read_csv(SYMBOL_FILE)
    trades = []

    for i, row in symbol_df.iterrows():
        symbol = row["issueSymbolIdentifier"]
        if not symbol:
            continue

        payload = {
            "fields": [
                "issueSymbolIdentifier", "issuerName", "tradeExecutionDate", "reportedTradeVolume",
                "lastSalePrice", "lastSaleYield", "tradeExecutionTime", "reportingPartySideCode"
            ],
            "dateRangeFilters": [{
                "fieldName": "tradeExecutionDate",
                "startDate": date_str,
                "endDate": date_str
            }],
            "compareFilters": [{
                "fieldName": "issueSymbolIdentifier",
                "fieldValue": symbol,
                "compareType": "EQUAL"
            }],
            "sortFields": ["-tradeExecutionDate", "-tradeExecutionTime"],
            "limit": 100,
            "offset": 0
        }

        try:
            response = requests.post(TRADE_URL, headers=headers, cookies=cookies, json=payload)
            response.raise_for_status()
            trade_data = json.loads(response.json().get("returnBody", {}).get("data", "[]"))

            for trade in trade_data:
                if trade.get("tradeExecutionDate") != date_str:
                    continue  # extra safety filter
                trade["ISIN"] = row.get("ISIN")
                trades.append(trade)

        except Exception:
            continue

        if progress_callback:
            progress_callback(i + 1, len(symbol_df))

        time.sleep(1)

    df = pd.DataFrame(trades)
    if df.empty:
        print("No trades found for the specified date.")
        return

    # Combine date and time, format to localized string
    df["Time"] = pd.to_datetime(df["tradeExecutionDate"] + " " + df["tradeExecutionTime"])
    df["Time"] = df["Time"].dt.strftime("%d/%m/%Y  %I:%M:%S %p").str.replace("AM", "a. m.").str.replace("PM", "p. m.")

    df["Size"] = df["reportedTradeVolume"].fillna(0).astype(float) / 1000
    df["CondCodes"] = ""
    df["type"] = ""
    df["date"] = df["tradeExecutionDate"]

    ffi_df = df[["ISIN", "issuerName", "Time", "Size", "lastSalePrice", "CondCodes", "lastSaleYield"]]
    ffi_df.columns = ["ISIN", "Issuer", "Time", "Size", "Price", "Condition", "Yield"]
    
    ensure_output_folder()
    
    # Save to CSV
    timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")
    output_path = os.path.join(OUTPUT_FOLDER, f"{FFI_OUTPUT_FILENAME}_{timestamp}.csv")
    ffi_df.to_csv(output_path, index=False)