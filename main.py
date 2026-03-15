import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
from engine import StatsEngine

class RailwayApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Indian Railways Delay Analyzer - Standard Edition")
        self.root.geometry("900x650")

        # 1. Initialize Engine
        try:
            # Ensure your file is named exactly this in the folder
            self.engine = StatsEngine("railway_data.csv")
        except Exception as e:
            messagebox.showerror("Data Error", f"Could not load railway_data.csv\n{e}")
            self.engine = None

        self.setup_ui()

    def setup_ui(self):
        # --- TOP SECTION: LIVE TRACKER ---
        live_frame = ttk.LabelFrame(self.root, text=" Live Train Tracker ", padding=10)
        live_frame.pack(fill="x", padx=20, pady=10)

        ttk.Label(live_frame, text="Enter Train No:").grid(row=0, column=0, padx=5)
        self.train_num_entry = ttk.Entry(live_frame, width=15)
        self.train_num_entry.grid(row=0, column=1, padx=5)
        
        ttk.Button(live_frame, text="Fetch Live Status", command=self.fetch_live).grid(row=0, column=2, padx=5)
        self.live_res_label = ttk.Label(live_frame, text="Ready", foreground="blue")
        self.live_res_label.grid(row=0, column=3, padx=20)

        # --- MIDDLE SECTION: ANALYSIS BUTTONS ---
        btn_frame = ttk.Frame(self.root, padding=10)
        btn_frame.pack(fill="x", padx=20)

        ttk.Button(btn_frame, text="Run Global Analysis", command=self.run_full_analysis).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Clear Terminal", command=self.clear_terminal).pack(side="left", padx=5)

        # --- BOTTOM SECTION: OUTPUT TERMINAL ---
        self.terminal = scrolledtext.ScrolledText(self.root, height=20, font=("Consolas", 10))
        self.terminal.pack(fill="both", expand=True, padx=20, pady=10)
        self.terminal.insert(tk.END, "System Ready. Click 'Run Global Analysis' to begin.\n" + "-"*50 + "\n")

    def run_full_analysis(self):
        if not self.engine: return
        self.terminal.insert(tk.END, "> Running ANOVA, Regression, and T-Tests on 19k records...\n")
        
        # Pulling from your Engine
        stats = self.engine.run_descriptive()
        ttest = self.engine.run_ttest()
        reg = self.engine.run_regression()
        
        self.terminal.insert(tk.END, f"[SUCCESS] Mean National Delay: {stats['mean']:.2f} mins\n")
        self.terminal.insert(tk.END, f"[SUCCESS] Regression R-Squared: {reg['r_squared']:.4f}\n")
        self.terminal.insert(tk.END, f"[SUCCESS] Statistical Significance (p): {ttest['p_val']:.5f}\n")
        self.terminal.insert(tk.END, "Analysis Complete.\n\n")

    def fetch_live(self):
        # Replace with your actual RapidAPI Key
        api_key = "8b3292a385msh27e8b9b0a4d0ab0p1f1e36jsna3970ee99e42"
        train_no = self.train_num_entry.get()
        
        if not train_no:
            messagebox.showwarning("Input Error", "Please enter a train number.")
            return

        self.live_res_label.config(text="Fetching...", foreground="orange")
        
        # Real API logic
        url = "https://indian-railway-irctc.p.rapidapi.com/api/v1/liveTrainStatus"
        headers = {"X-RapidAPI-Key": api_key, "X-RapidAPI-Host": "indian-railway-irctc.p.rapidapi.com"}
        
        try:
            response = requests.get(url, headers=headers, params={"trainNo": train_no}, timeout=5)
            if response.status_code == 200:
                data = response.json()
                delay = data.get('delay', '0')
                self.live_res_label.config(text=f"Delay: {delay} mins", foreground="red")
            else:
                self.live_res_label.config(text="API Error", foreground="red")
        except:
            self.live_res_label.config(text="Conn. Failed", foreground="red")

    def clear_terminal(self):
        self.terminal.delete('1.0', tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = RailwayApp(root)
    root.mainloop()