import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
from config import get_today_str
from core.instruments import update_instruments
from core.trades import download_trades

def main():
    root = tk.Tk()
    root.title("FINRA Bond Query")
    root.geometry("500x250")
    root.configure(bg="#06369D")

    # General styles
    label_style = {"bg": "#06369D", "fg": "white", "font": ("Calibri", 10)}
    entry_style = {"width": 60}

    # Input fields
    tk.Label(root, text="XSRF Token:", **label_style).pack()
    token_entry = tk.Entry(root, **entry_style)
    token_entry.pack()

    tk.Label(root, text="Date (YYYY-MM-DD):", **label_style).pack()
    date_entry = tk.Entry(root, width=20)
    date_entry.insert(0, get_today_str())
    date_entry.pack()

    status_label = tk.Label(root, text="", fg="white", bg="#06369D", font=("Arial", 10, "italic"))
    status_label.pack(pady=5)

    progress = ttk.Progressbar(root, length=400, mode="determinate")
    progress.pack(pady=5)

    def reset_progress():
        progress["value"] = 0
        progress.update()

    def update_status(msg):
        status_label.config(text=msg)
        status_label.update()

    def progress_callback(current, total):
        progress["maximum"] = total
        progress["value"] = current
        progress.update()

    def add_instruments():
        token = token_entry.get().strip()
        date_str = date_entry.get().strip()
        if not token or not date_str:
            messagebox.showerror("Error", "Required fields are missing.")
            return

        update_status("Updating instruments...")
        file_path = filedialog.askopenfilename(
            title="Select a CSV file with CUSIP and ISIN",
            filetypes=[("CSV files", "*.csv")]
        )
        if not file_path:
            return

        try:
            df = pd.read_csv(file_path)
            if df.shape[1] < 2:
                raise ValueError("The file must contain at least two columns (CUSIP and ISIN).")
            new_cusips = list(zip(df.iloc[:, 0], df.iloc[:, 1]))
            count = update_instruments(token, date_str, new_cusips)
            update_status(f"{count} instruments were updated.")
        except Exception as e:
            messagebox.showerror("File Error", str(e))
        finally:
            reset_progress()

    def download():
        token = token_entry.get().strip()
        date_str = date_entry.get().strip()
        if not token or not date_str:
            messagebox.showerror("Error", "Required fields are missing.")
            return

        update_status("Downloading trades...")
        try:
            download_trades(token, date_str, progress_callback)
            update_status("Query completed!")
            messagebox.showinfo("Success", "Data saved successfully.")
        except Exception as e:
            messagebox.showerror("Download Error", str(e))
        finally:
            reset_progress()

    # Buttons
    frame = tk.Frame(root, bg="#06369D")
    frame.pack(pady=10)

    btn1 = tk.Button(
        frame,
        text="Add Instruments",
        command=add_instruments,
        bg="#ED8B00",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=5
    )
    btn1.grid(row=0, column=0, padx=10)

    btn2 = tk.Button(
        frame,
        text="Download Trades",
        command=download,
        bg="#1FC3B3",
        fg="black",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=5
    )
    btn2.grid(row=0, column=1, padx=10)

    root.mainloop()

if __name__ == "__main__":
    main()