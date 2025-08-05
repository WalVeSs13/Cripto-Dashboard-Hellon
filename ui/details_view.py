import tkinter as tk
from tkinter import Toplevel, messagebox
from services.api_client import get_crypto_history
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def show_crypto_details(parent, coin_id):
    try:
        history = get_crypto_history(coin_id)

        prices = history["prices"]
        times = [i for i in range(len(prices))]
        values = [p[1] for p in prices]

        window = Toplevel(parent)
        window.title(f"Histórico: {coin_id}")
        window.geometry("600x400")

        fig, ax = plt.subplots(figsize=(6, 4))
        ax.plot(times, values, label="Preço (USD)")
        ax.set_title("Histórico de 7 dias")
        ax.set_xlabel("Tempo")
        ax.set_ylabel("Preço em USD")
        ax.legend()

        canvas = FigureCanvasTkAgg(fig, master=window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    except Exception as e:
        messagebox.showerror("Erro", str(e))
