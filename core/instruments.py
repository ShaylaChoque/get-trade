import pandas as pd, json, time, os, requests
from config import SYMBOL_URL, SYMBOL_FILE

def update_instruments(xsrf_token, date_str, new_cusips):
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "origin": "https://www.finra.org",
        "referer": "https://www.finra.org/",
        "x-xsrf-token": xsrf_token,
        "user-agent": "Mozilla/5.0"
    }
    cookies = {"XSRF-TOKEN": xsrf_token}

    if os.path.exists(SYMBOL_FILE):
        symbol_df = pd.read_csv(SYMBOL_FILE)
    else:
        symbol_df = pd.DataFrame(columns=["ISIN", "cusip", "issueSymbolIdentifier", "issuerName"])

    new_entries = []

    for cusip, isin in new_cusips:
        if symbol_df.empty or not (symbol_df['cusip'] == cusip).any():
            payload = {
                "fields": ["cusip", "issueSymbolIdentifier", "issuerName"],
                "orFilters": [{
                    "compareFilters": [
                        {"fieldName": "cusip", "fieldValue": cusip, "compareType": "EQUAL"},
                        {"fieldName": "issueSymbolIdentifier", "fieldValue": cusip, "compareType": "EQUAL"}
                    ],
                    "dateRangeFilters": [{"fieldName": "tradeExecutionDate", "startDate": date_str, "endDate": date_str}]
                }],
                "offset": 0,
                "limit": 1
            }
            try:
                response = requests.post(SYMBOL_URL, headers=headers, cookies=cookies, json=payload)
                response.raise_for_status()
                data = json.loads(response.json().get("returnBody", {}).get("data", "[]"))
                symbol = data[0] if data else {"cusip": cusip, "issueSymbolIdentifier": None, "issuerName": None}
                symbol["ISIN"] = isin
                new_entries.append(symbol)
            except Exception:
                new_entries.append({"cusip": cusip, "issueSymbolIdentifier": None, "issuerName": None, "ISIN": isin})
            time.sleep(1)

    if new_entries:
        new_df = pd.DataFrame(new_entries)
        symbol_df = pd.concat([symbol_df, new_df], ignore_index=True)
        symbol_df.to_csv(SYMBOL_FILE, index=False)

    return len(new_entries)