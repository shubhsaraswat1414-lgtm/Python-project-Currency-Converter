import pandas as pd
import matplotlib.pyplot as plt

class RateTracker:

    def __init__(self, file):
        self.file = file
        self.data = pd.read_csv(file)

    def average_rate(self):
        return round(self.data["Rate"].mean(), 2)

    def highest_rate(self):
        return self.data["Rate"].max()

    def lowest_rate(self):
        return self.data["Rate"].min()

    def show_history(self):
        print("\nHISTORICAL RATES:")
        for index, row in self.data.iterrows():
            print(f"{row['Date']} : {row['Rate']}")
    
    def plot_graph(self):
        """Display a line graph of exchange rates over time"""
        plt.figure(figsize=(12, 6))
        plt.plot(self.data["Date"], self.data["Rate"], marker='o', linewidth=2, markersize=8, color='#2E86AB')
        
        plt.title("USD to INR Exchange Rate Trend", fontsize=16, fontweight='bold')
        plt.xlabel("Date", fontsize=12)
        plt.ylabel("Exchange Rate (INR)", fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        
        # Add average line
        avg_rate = self.average_rate()
        plt.axhline(y=avg_rate, color='red', linestyle='--', linewidth=2, label=f'Average: {avg_rate}')
        plt.legend(fontsize=10)
        
        plt.tight_layout()
        plt.show() 