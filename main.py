"""
Konversi Mata Uang 2025 - Main GUI Application
Proyek: Konversi Mata Uang dengan data IMF
Mata Kuliah: Algoritma & Pemrograman
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import converter
import os


class CurrencyConverterGUI:
    """
    Main GUI Class untuk Konversi Mata Uang 2025.
    Mengelola seluruh interface dan interaksi user.
    """
    
    def __init__(self, root):
        """
        Inisialisasi GUI dan load data.
        """
        self.root = root
        self.root.title("Currency Converter 2025 - IMF Data")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Load data dari JSON
        try:
            data_path = os.path.join("data", "imf_rates_2025.json")
            self.rates_data = converter.load_exchange_rates(data_path)
            self.currencies = converter.get_available_currencies(self.rates_data)
            self.metadata = converter.get_metadata(self.rates_data)
        except FileNotFoundError as e:
            messagebox.showerror("Error", str(e))
            self.root.destroy()
            return
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memuat data: {e}")
            self.root.destroy()
            return
        
        # History list untuk menyimpan konversi
        self.conversion_history = []
        
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        """Setup seluruh UI components dan layout."""
        # Title/Header
        header_frame = tk.Frame(self.root, bg="#2c3e50", pady=15)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame,
            text="Currency Converter 2025",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack()
        
        subtitle = tk.Label(
            header_frame,
            text=f"Data Source: {self.metadata.get('source', 'IMF')} - {self.metadata.get('date', '2025')}",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        subtitle.pack()
        
        # Notebook untuk tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Converter
        self.converter_tab = tk.Frame(self.notebook)
        self.notebook.add(self.converter_tab, text="  Currency Converter  ")
        
        # Tab 2: Multi-Currency Calculator
        self.multi_currency_tab = tk.Frame(self.notebook)
        self.notebook.add(self.multi_currency_tab, text="  Multi-Currency Calculator  ")
        
        # Tab 3: History (BARU)
        self.history_tab = tk.Frame(self.notebook)
        self.notebook.add(self.history_tab, text="  History  ")
        
        # Setup ketiga tabs
        self.create_converter_tab()
        self.create_multi_currency_tab()
        self.create_history_tab()  # Panggil fungsi baru
    
    def create_converter_tab(self):
        """Membuat UI untuk tab Currency Converter (konversi dasar)"""
        main_container = tk.Frame(self.converter_tab, padx=20, pady=20)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Gunakan grid untuk bagi space vertikal
        main_container.grid_rowconfigure(5, weight=1)  # Weight besar untuk history_frame
        main_container.grid_columnconfigure(0, weight=1)
        
        # === FROM CURRENCY SECTION ===
        from_frame = tk.LabelFrame(main_container, text=" From Currency ", font=("Arial", 11, "bold"), padx=15, pady=15)
        from_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        
        tk.Label(from_frame, text="Select Currency:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
        
        self.from_currency_var = tk.StringVar()
        self.from_currency_combo = ttk.Combobox(
            from_frame,
            textvariable=self.from_currency_var,
            values=self.currencies,
            state="readonly",
            width=25,
            font=("Arial", 10)
        )
        self.from_currency_combo.grid(row=0, column=1, padx=(10, 0), pady=5)
        self.from_currency_combo.set("USD")
        
        tk.Label(from_frame, text="Amount:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
        
        self.amount_entry = tk.Entry(from_frame, width=28, font=("Arial", 11))
        self.amount_entry.grid(row=1, column=1, padx=(10, 0), pady=5)
        self.amount_entry.insert(0, "100")
        
        self.amount_entry.bind("<Return>", lambda e: self.perform_conversion())
        
        self.from_currency_name_label = tk.Label(from_frame, text="", font=("Arial", 9), fg="#7f8c8d")
        self.from_currency_name_label.grid(row=2, column=0, columnspan=2, pady=(5, 0))
        
        self.from_currency_combo.bind("<<ComboboxSelected>>", self.update_currency_names)
        
        # === SWAP BUTTON ===
        swap_frame = tk.Frame(main_container)
        swap_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        self.swap_button = tk.Button(
            swap_frame,
            text="⇄ Swap",
            command=self.swap_currencies,
            font=("Arial", 10, "bold"),
            bg="#3498db",
            fg="white",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        self.swap_button.pack()
        
        # === TO CURRENCY SECTION ===
        to_frame = tk.LabelFrame(main_container, text=" To Currency ", font=("Arial", 11, "bold"), padx=15, pady=15)
        to_frame.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        
        tk.Label(to_frame, text="Select Currency:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
        
        self.to_currency_var = tk.StringVar()
        self.to_currency_combo = ttk.Combobox(
            to_frame,
            textvariable=self.to_currency_var,
            values=self.currencies,
            state="readonly",
            width=25,
            font=("Arial", 10)
        )
        self.to_currency_combo.grid(row=0, column=1, padx=(10, 0), pady=5)
        self.to_currency_combo.set("IDR")
        
        self.to_currency_name_label = tk.Label(to_frame, text="", font=("Arial", 9), fg="#7f8c8d")
        self.to_currency_name_label.grid(row=1, column=0, columnspan=2, pady=(5, 0))
        
        self.to_currency_combo.bind("<<ComboboxSelected>>", self.update_currency_names)
        
        # === CONVERT BUTTON ===
        convert_button_frame = tk.Frame(main_container)
        convert_button_frame.grid(row=3, column=0, columnspan=2, pady=15)
        
        self.convert_button = tk.Button(
            convert_button_frame,
            text="Convert",
            command=self.perform_conversion,
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            padx=40,
            pady=10,
            cursor="hand2"
        )
        self.convert_button.pack()
        
        # === RESULT SECTION ===
        result_frame = tk.LabelFrame(main_container, text=" Result ", font=("Arial", 11, "bold"), padx=15, pady=15)
        result_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        
        self.result_label = tk.Label(
            result_frame,
            text="Enter amount and click Convert",
            font=("Arial", 14),
            fg="#2c3e50",
            wraplength=500,
            justify="center"
        )
        self.result_label.pack(pady=10)
        
        self.rate_label = tk.Label(
            result_frame,
            text="",
            font=("Arial", 10),
            fg="#7f8c8d"
        )
        self.rate_label.pack()
        
    def create_multi_currency_tab(self):
        """Membuat UI untuk tab Multi-Currency Calculator"""
        main_container = tk.Frame(self.multi_currency_tab, padx=20, pady=20)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Grid layout dengan weight proporsional
        main_container.grid_rowconfigure(2, weight=2)  # Lebih besar untuk checkboxes
        main_container.grid_rowconfigure(6, weight=3)  # Lebih besar untuk results table
        main_container.grid_columnconfigure(0, weight=1)
        
        desc_label = tk.Label(
            main_container,
            text="Convert one currency to multiple currencies at once",
            font=("Arial", 11, "italic"),
            fg="#7f8c8d"
        )
        desc_label.grid(row=0, column=0, sticky="w", pady=(0, 15))
        
        # Input section
        input_frame = tk.LabelFrame(main_container, text=" Input ", font=("Arial", 11, "bold"), padx=15, pady=15)
        input_frame.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        
        tk.Label(input_frame, text="From Currency:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
        
        self.multi_from_currency_var = tk.StringVar()
        self.multi_from_currency_combo = ttk.Combobox(
            input_frame,
            textvariable=self.multi_from_currency_var,
            values=self.currencies,
            state="readonly",
            width=25,
            font=("Arial", 10)
        )
        self.multi_from_currency_combo.grid(row=0, column=1, padx=(10, 0), pady=5)
        self.multi_from_currency_combo.set("USD")
        
        tk.Label(input_frame, text="Amount:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
        
        self.multi_amount_entry = tk.Entry(input_frame, width=28, font=("Arial", 11))
        self.multi_amount_entry.grid(row=1, column=1, padx=(10, 0), pady=5)
        self.multi_amount_entry.insert(0, "1000")
        
        # Target currencies selection - HAPUS height fixed agar expandable
        target_frame = tk.LabelFrame(main_container, text=" Select Target Currencies ", font=("Arial", 11, "bold"), padx=15, pady=15)
        target_frame.grid(row=2, column=0, sticky="nsew", pady=(0, 10))
        
        canvas = tk.Canvas(target_frame)  # Hapus height=200
        scrollbar = ttk.Scrollbar(target_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)  # Expand full
        scrollbar.pack(side="right", fill="y")
        
        # Checkboxes (3 kolom)
        self.currency_checkboxes = {}
        row = 0
        col = 0
        for currency in self.currencies:
            var = tk.BooleanVar()
            name = converter.get_currency_name(currency, self.rates_data)
            cb = tk.Checkbutton(
                scrollable_frame,
                text=f"{currency} - {name}",
                variable=var,
                font=("Arial", 9)
            )
            cb.grid(row=row, column=col, sticky="w", padx=10, pady=2)
            self.currency_checkboxes[currency] = var
            
            col += 1
            if col > 2:
                col = 0
                row += 1
        
        # Quick select buttons
        quick_select_frame = tk.Frame(main_container)
        quick_select_frame.grid(row=3, column=0, sticky="ew", pady=(0, 10))
        
        tk.Button(quick_select_frame, text="Select Major Currencies", command=self.select_major_currencies, font=("Arial", 9), cursor="hand2").pack(side=tk.LEFT, padx=5)
        tk.Button(quick_select_frame, text="Select Asian Currencies", command=self.select_asian_currencies, font=("Arial", 9), cursor="hand2").pack(side=tk.LEFT, padx=5)
        tk.Button(quick_select_frame, text="Select All", command=self.select_all_currencies, font=("Arial", 9), cursor="hand2").pack(side=tk.LEFT, padx=5)
        tk.Button(quick_select_frame, text="Clear All", command=self.clear_all_currencies, font=("Arial", 9), cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        # Calculate button
        calc_button = tk.Button(
            main_container,
            text="Calculate",
            command=self.calculate_multi_currency,
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            padx=40,
            pady=10,
            cursor="hand2"
        )
        calc_button.grid(row=4, column=0, pady=10)

        # Tombol Save to History di samping Calculate
        save_history_btn = tk.Button(
            main_container,
            text="Save to History",
            command=self.save_multi_to_history,
            font=("Arial", 10, "bold"),
            bg="#3498db",
            fg="white",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        save_history_btn.grid(row=4, column=0, pady=(0, 10), sticky="e") 
        
        # Status label
        self.multi_status_label = tk.Label(
            main_container,
            text="",
            font=("Arial", 10, "bold"),
            fg="#27ae60",
            wraplength=800
        )
        self.multi_status_label.grid(row=5, column=0, sticky="w", pady=5)
        
        # Results table
        results_frame = tk.LabelFrame(main_container, text=" Results ", font=("Arial", 11, "bold"), padx=10, pady=10)
        results_frame.grid(row=6, column=0, sticky="nsew")
        
        tree_frame = tk.Frame(results_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        self.multi_results_tree = ttk.Treeview(
            tree_frame,
            columns=("Currency", "Name", "Amount", "Rate"),
            show="headings",
            height=15  
        )
        
        self.multi_results_tree.heading("Currency", text="Currency")
        self.multi_results_tree.heading("Name", text="Currency Name")
        self.multi_results_tree.heading("Amount", text="Converted Amount")
        self.multi_results_tree.heading("Rate", text="Exchange Rate")
        
        self.multi_results_tree.column("Currency", width=80, anchor="center")
        self.multi_results_tree.column("Name", width=250, anchor="w")
        self.multi_results_tree.column("Amount", width=180, anchor="e")
        self.multi_results_tree.column("Rate", width=150, anchor="e")
        
        results_scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.multi_results_tree.yview)
        self.multi_results_tree.configure(yscrollcommand=results_scrollbar.set)
        
        self.multi_results_tree.grid(row=0, column=0, sticky="nsew")
        results_scrollbar.grid(row=0, column=1, sticky="ns")
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Pesan awal
        self.multi_results_tree.insert("", tk.END, values=("", "Select currencies and click Calculate", "", ""))
    
    def create_history_tab(self):
        """Tab khusus untuk menampilkan riwayat konversi secara full"""
        container = tk.Frame(self.history_tab, padx=20, pady=20)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Label judul
        title_label = tk.Label(
            container,
            text="Conversion History",
            font=("Arial", 16, "bold"),
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 10))
        
        # Frame untuk ScrolledText dan tombol
        content_frame = tk.Frame(container)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # ScrolledText besar
        self.history_text = scrolledtext.ScrolledText(
            content_frame,
            font=("Courier", 10),
            wrap=tk.WORD,
            state=tk.DISABLED,
            bg="white",
            relief=tk.SUNKEN,
            bd=2
        )
        self.history_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Tombol Clear History
        clear_btn = tk.Button(
            content_frame,
            text="Clear All History",
            command=self.clear_history,
            font=("Arial", 10, "bold"),
            bg="#e74c3c",
            fg="white",
            padx=20,
            cursor="hand2"
        )
        clear_btn.pack()
        
        # Pesan awal
        self.history_text.config(state=tk.NORMAL)
        self.history_text.insert(tk.END, "No conversions yet. History will appear here after you convert currencies.\n\n")
        self.history_text.config(state=tk.DISABLED)

    def update_currency_names(self, event=None):
        from_curr = self.from_currency_var.get()
        to_curr = self.to_currency_var.get()
        
        if from_curr:
            from_name = converter.get_currency_name(from_curr, self.rates_data)
            self.from_currency_name_label.config(text=from_name)
        
        if to_curr:
            to_name = converter.get_currency_name(to_curr, self.rates_data)
            self.to_currency_name_label.config(text=to_name)
    
    def perform_conversion(self):
        amount_str = self.amount_entry.get()
        from_curr = self.from_currency_var.get()
        to_curr = self.to_currency_var.get()
        
        is_valid, amount, error_msg = converter.validate_amount(amount_str)
        if not is_valid:
            messagebox.showerror("Invalid Input", error_msg)
            return
        
        if not from_curr or not to_curr:
            messagebox.showerror("Error", "Please select both currencies")
            return
        
        try:
            result, rate = converter.convert_currency(amount, from_curr, to_curr, self.rates_data)
            
            from_symbol = converter.get_currency_symbol(from_curr, self.rates_data)
            to_symbol = converter.get_currency_symbol(to_curr, self.rates_data)
            
            result_text = f"{from_symbol} {converter.format_currency(amount)} {from_curr} = {to_symbol} {converter.format_currency(result)} {to_curr}"
            self.result_label.config(text=result_text, fg="#27ae60")
            
            rate_text = f"Exchange Rate: 1 {from_curr} = {converter.format_currency(rate, 4)} {to_curr}"
            self.rate_label.config(text=rate_text)
            
            self.add_to_history(amount, from_curr, result, to_curr, rate)
            
        except Exception as e:
            messagebox.showerror("Conversion Error", str(e))
    
    def swap_currencies(self):
        from_curr = self.from_currency_var.get()
        to_curr = self.to_currency_var.get()
        
        self.from_currency_var.set(to_curr)
        self.to_currency_var.set(from_curr)
        
        self.update_currency_names()
        
        if self.amount_entry.get().strip():
            self.perform_conversion()
    
    def add_to_history(self, from_amount: float, from_curr: str, to_amount: float, to_curr: str, rate: float):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Format tanggal lengkap
        
        from_symbol = converter.get_currency_symbol(from_curr, self.rates_data)
        to_symbol = converter.get_currency_symbol(to_curr, self.rates_data)
        
        entry = f"[{timestamp}] {from_symbol}{converter.format_currency(from_amount, 2)} {from_curr} → {to_symbol}{converter.format_currency(to_amount, 2)} {to_curr} (Rate: {converter.format_currency(rate, 6)})"
        
        self.conversion_history.append(entry)
        
        self.history_text.config(state=tk.NORMAL)
        self.history_text.insert(tk.END, entry + "\n\n")
        self.history_text.config(state=tk.DISABLED)
        self.history_text.see(tk.END)  # Scroll ke entri terbaru
    
    def clear_history(self):
        if not self.conversion_history:
            messagebox.showinfo("Info", "History is already empty")
            return
        
        if messagebox.askyesno("Confirm", "Clear all conversion history?"):
            self.conversion_history.clear()
            self.history_text.config(state=tk.NORMAL)
            self.history_text.delete("1.0", tk.END)
            self.history_text.insert(tk.END, "History cleared.\n\n")
            self.history_text.config(state=tk.DISABLED)
    
    def select_major_currencies(self):
        major = ["USD", "EUR", "GBP", "JPY", "CNY", "CHF", "AUD", "CAD"]
        for curr, var in self.currency_checkboxes.items():
            var.set(curr in major)
    
    def select_asian_currencies(self):
        asian = ["JPY", "CNY", "INR", "KRW", "IDR", "MYR", "SGD", "THB", "PHP", "VND", "PKR", "BDT"]
        for curr, var in self.currency_checkboxes.items():
            var.set(curr in asian)
    
    def select_all_currencies(self):
        for var in self.currency_checkboxes.values():
            var.set(True)
    
    def clear_all_currencies(self):
        for var in self.currency_checkboxes.values():
            var.set(False)
        
    
    def calculate_multi_currency(self):
        """Kalkulasi multi-currency conversion"""
        # Inisialisasi last results
        self.last_multi_results = {}
        # Reset status label
        self.multi_status_label.config(text="", fg="#27ae60")
        
        amount_str = self.multi_amount_entry.get()
        from_curr = self.multi_from_currency_var.get()
        
        is_valid, amount, error_msg = converter.validate_amount(amount_str)
        if not is_valid:
            self.multi_status_label.config(text=f"Error: {error_msg}", fg="#e74c3c")
            return
        
        target_currencies = [curr for curr, var in self.currency_checkboxes.items() if var.get()]
        
        if not target_currencies:
            self.multi_status_label.config(text="Warning: Please select at least one target currency", fg="#e67e22")
            return
        
        if from_curr in target_currencies:
            target_currencies.remove(from_curr)
        
        if not target_currencies:
            self.multi_status_label.config(text="Warning: Please select at least one target currency different from source", fg="#e67e22")
            return
        
        try:
            results = converter.multi_currency_convert(amount, from_curr, target_currencies, self.rates_data)
            
            # Bersihkan tabel hasil
            for item in self.multi_results_tree.get_children():
                self.multi_results_tree.delete(item)
            
            if not results:
                self.multi_results_tree.insert("", tk.END, values=("", "No valid results", "", ""))
                self.multi_status_label.config(text="Info: No results to display", fg="#7f8c8d")
                return
            
            # Isi tabel dengan hasil
            inserted_count = 0
            for curr, (conv_amount, rate) in results.items():
                try:
                    name = converter.get_currency_name(curr, self.rates_data)
                    amount_str = f"{converter.format_currency(conv_amount)} {curr}"
                    rate_str = converter.format_currency(rate, 4)
                    
                    self.multi_results_tree.insert("", tk.END, values=(curr, name, amount_str, rate_str))
                    inserted_count += 1

                    # Simpan hasil untuk save to history
                    self.last_multi_results = results
                except Exception:
                    continue
            
            # Memastikan item dapat terlihat
            children = self.multi_results_tree.get_children()
            if children:
                self.multi_results_tree.see(children[0])  # Focus ke item pertama
                self.multi_results_tree.yview_moveto(0)   # Scroll ke atas
            
            # Update GUI
            self.root.update_idletasks()
            
            # Tampilkan pesan sukses
            if inserted_count > 0:
                self.multi_status_label.config(text=f"Success: Converted to {inserted_count} currencies!")
            else:
                self.multi_results_tree.insert("", tk.END, values=("", "Failed to display results", "", ""))
                self.multi_status_label.config(text="Warning: Results calculated but could not be displayed", fg="#e74c3c")
                
        except Exception as e:
            self.multi_status_label.config(text=f"Calculation Error: {str(e)}", fg="#e74c3c")
        
    def save_multi_to_history(self):
        """Simpan hasil multi-conversion saat ini ke history"""
        if not hasattr(self, 'last_multi_results') or not self.last_multi_results:
            messagebox.showinfo("Info", "No multi-conversion results to save yet.")
            return
        
        amount = float(self.multi_amount_entry.get())
        from_curr = self.multi_from_currency_var.get()
        target_count = len(self.last_multi_results)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Header multi
        header = f"[{timestamp}] MULTI CONVERSION: {converter.format_currency(amount)} {from_curr} → {target_count} currencies\n"
        
        # List hasil singkat
        details = ""
        for curr, (conv_amount, rate) in self.last_multi_results.items():
            symbol = converter.get_currency_symbol(curr, self.rates_data)
            details += f"  • {symbol}{converter.format_currency(conv_amount)} {curr} (rate: {converter.format_currency(rate, 4)})\n"
        
        entry = header + details + "\n"
        
        # Tambah ke history global
        self.conversion_history.append(entry)
        
        # Update tab History
        self.history_text.config(state=tk.NORMAL)
        self.history_text.insert(tk.END, entry)
        self.history_text.config(state=tk.DISABLED)
        self.history_text.see(tk.END)
        
        messagebox.showinfo("Success", f"Multi-conversion saved to History tab!")


def main():
    root = tk.Tk()
    app = CurrencyConverterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()