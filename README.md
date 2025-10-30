# 📊 GetTrade

**GetTrade** is a desktop application built in Python that extracts and processes public trade history data from FINRA’s Fixed Income Market. While this data is openly available, accessing and structuring it for analysis can be challenging due to the complexity of the source format. GetTrade simplifies this process by offering a user-friendly interface and automated data retrieval.

---

## 🧱 Project Structure

- `main.py`: GUI interface built with Tkinter
- `config.py`: Configuration constants and utility functions
- `instruments.py`: Logic to update instrument metadata (CUSIP/ISIN)
- `trades.py`: Logic to retrieve trade history for registered instruments
- `sample_instruments.csv`: Example input file for instrument updates
- `cusip_to_symbol.csv`: Local cache of instrument metadata
- `ffi_trades_*.csv`: Output files containing formatted trade data

---

## ⚙️ Requirements

- Python ≥ 3.9

Required packages:

```bash
pandas
requests
openpyxl
tkinter
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

Launch the application:

```bash
python main.py
```

The GUI will prompt you to:

1. Enter your XSRF token and target date.
2. Upload a CSV file containing CUSIP and ISIN pairs.
3. Download trade data for the selected instruments.

---

## 📁 Input Format

The CSV file for instrument updates must follow this structure:

```csv
CUSIP,ISIN
N15516AF9,USN15516AF97
```

Only the first two columns are required. Additional columns will be ignored.

---

## 🧨 Packaging as Executable (.exe)

To distribute GetTrade as a standalone executable, use [PyInstaller](https://pyinstaller.org/):

```bash
pip install pyinstaller
pyinstaller --onefile main.py
```

This will generate a `.exe` file in the `dist/` folder. Note:

- GUI elements may behave differently depending on OS.
- Ensure all required files (e.g., `cusip_to_symbol.csv`) are accessible at runtime.
- Antivirus software may flag `.exe` files during first-time execution.

---

## 🧠 Known Issues

- FINRA’s API may throttle requests if too many are made in a short time.
- Missing or invalid XSRF tokens will result in failed queries.
- Trade data may be incomplete if instruments are not properly registered.

## 🌐 Data Source

GetTrade uses public data from FINRA’s [Fixed Income Data Center](https://www.finra.org/finra-data/fixed-income), which provides trade history and bond market activity.


¡Esooo, Shayla! 👀 Entonces vamos a dejar tu manual con ese tono narrativo tuyo, pero bien pulido para que combine con tus imágenes. Aquí va la versión final, con tus capturas en mente:

---

## 📘 User Manual

When you run GetTrade, you’ll see a simple window like this:

![Main Window](assets/image.png)

To use the app, you’ll need an **XSRF Token** from FINRA’s [Fixed Income Data Center](https://www.finra.org/finra-data/fixed-income). This token lets the app access trade history and update instrument data.

Here’s how to get it:

1. Go to the FINRA Fixed Income page and test the Trade History section by entering any valid CUSIP.
2. Open your browser’s inspection panel with `Ctrl + Shift + I`.
3. Go to the **Network** tab.

![Network Tab](assets/image-1.png)

4. Look for a request called `CorporateAndAgencyTradeHistory`.
5. Click on it, go to the **Headers** section, and scroll to the bottom.
6. You’ll find a field called `x-xsrf-token`. Copy that value.

![XSRF Token Location](assets/image-2.png)

Paste the token into the app, choose your date, and you’re ready to:

- Upload a CSV with CUSIP and ISIN to update instruments.
- Download trade history for those instruments.

That’s it — once you’ve got the token, the rest is smooth sailing 🚀