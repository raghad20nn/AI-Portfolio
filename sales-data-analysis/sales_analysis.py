from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

class DataHandler:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
    def load_data(self):
        self.df = pd.read_csv(self.file_path)
    def preprocess_data(self):
        self.df["Sales"] = self.df["Sales"].fillna(0)
        self.df["Date"] = pd.to_datetime(self.df["Date"])

class SalesDataAnalyzer(DataHandler):
    def total_sales(self):
        return self.df["Sales"].sum()
    def average_sales(self):
        return self.df["Sales"].mean()
    def sales_trend(self):
        return self.df.sort_values("Date")

class SalesVisualizer:
    def __init__(self, analyzer):
        self.analyzer = analyzer
    def plot_sales_trend(self):
        data = self.analyzer.sales_trend()
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(data["Date"], data["Sales"], marker="o")
        ax.set(title="Sales Trend Over Time", xlabel="Date", ylabel="Sales Amount")
        ax.grid(True)
        fig.autofmt_xdate()
        fig.tight_layout()
        fig.savefig(Path(__file__).with_name("sales_trend.png"), dpi=140)
        plt.close(fig)

if __name__ == "__main__":
    sales = SalesDataAnalyzer(Path(__file__).with_name("sales_data.csv"))
    sales.load_data()
    sales.preprocess_data()
    print("Total Sales:", round(sales.total_sales(), 2))
    print("Average Sales:", round(sales.average_sales(), 2))
    SalesVisualizer(sales).plot_sales_trend()
