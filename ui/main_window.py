import tkinter as tk
from tkinter import ttk, messagebox
from services.api_client import get_top_cryptos
from ui.details_view import show_crypto_details
from PIL import Image, ImageTk  
import os

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 CriptoDashboard")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        icon_path = os.path.join("assets", "icon.png")
        if os.path.exists(icon_path):
            self.root.iconphoto(False, tk.PhotoImage(file=icon_path))

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.build_ui()

    def build_ui(self):
        top_frame = ttk.Frame(self.root, padding=10)
        top_frame.pack(fill=tk.X)

        logo_path = os.path.join("assets", "logo.png")
        if os.path.exists(logo_path):
            img = Image.open(logo_path).resize((40, 40))
            self.logo_img = ImageTk.PhotoImage(img)
            logo_label = ttk.Label(top_frame, image=self.logo_img)
            logo_label.pack(side=tk.LEFT, padx=(0, 10))

        title_label = ttk.Label(top_frame, text="CriptoDashboard", font=("Segoe UI", 18, "bold"))
        title_label.pack(side=tk.LEFT)

        content_frame = ttk.Frame(self.root, padding=(10, 5))
        content_frame.pack(fill=tk.BOTH, expand=True)

        columns = ("Name", "Price", "Change", "Rank")
        self.tree = ttk.Treeview(content_frame, columns=columns, show='headings', height=15)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor=tk.CENTER)

        self.tree.pack(fill=tk.BOTH, expand=True)

        bottom_frame = ttk.Frame(self.root, padding=10)
        bottom_frame.pack(fill=tk.X)

        self.refresh_button = ttk.Button(bottom_frame, text="🔄 Atualizar Dados", command=self.load_data)
        self.refresh_button.pack(side=tk.LEFT)

        self.status_label = ttk.Label(bottom_frame, text="Status: pronto", relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(fill=tk.X, side=tk.BOTTOM, pady=5)

        self.tree.bind("<Double-1>", self.open_details)

        self.load_data()

    def load_data(self):
        self.status_label.config(text="Status: carregando dados...")
        self.root.update_idletasks()
        try:
            data = get_top_cryptos()
            for item in self.tree.get_children():
                self.tree.delete(item)
            for coin in data:
                self.tree.insert("", tk.END, values=(
                    coin["name"],
                    f"${coin['current_price']:.2f}",
                    f"{coin['price_change_percentage_24h']:.2f}%",
                    coin["market_cap_rank"]
                ), tags=(coin["id"],))
            self.status_label.config(text="Status: dados atualizados com sucesso.")
        except Exception as e:
            messagebox.showerror("Erro ao carregar dados", str(e))
            self.status_label.config(text="Status: erro ao carregar dados.")

    def open_details(self, event):
        selected_item = self.tree.focus()
        tags = self.tree.item(selected_item, "tags")
        if tags:
            coin_id = tags[0]
            show_crypto_details(self.root, coin_id)
