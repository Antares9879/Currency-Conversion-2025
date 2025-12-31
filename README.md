# 💱 Currency Converter 2025

Aplikasi konversi mata uang berbasis GUI menggunakan Python dan Tkinter dengan data resmi dari International Monetary Fund (IMF) untuk periode 12 Desember 2025.

## 📋 Deskripsi Proyek

Proyek ini dibuat untuk memenuhi tugas mata kuliah Algoritma & Pemrograman. Aplikasi ini memungkinkan pengguna untuk:
- Mengkonversi mata uang dengan data resmi IMF
- Melihat history konversi
- Menggunakan kalkulator multi-currency untuk konversi ke beberapa mata uang sekaligus
- Interface GUI yang user-friendly menggunakan Tkinter

## 🎯 Fitur Utama

### 1. Konversi Mata Uang Dasar
- Pilih mata uang asal dan tujuan dari dropdown
- Input jumlah uang yang ingin dikonversi
- Tombol Convert untuk eksekusi konversi
- Fitur Swap untuk menukar posisi mata uang asal dan tujuan
- Tampilan rate/kurs yang digunakan
- Tampilan tanggal data (Desember 2025)

### 2. History Konversi
- Menyimpan semua konversi yang telah dilakukan
- Tampilan chronological dari konversi terakhir
- Tombol Clear History untuk menghapus semua riwayat
- Format: "100 USD = 1,550,000 IDR @ 15,500.00"

### 3. Kalkulator Multi-Currency
- Konversi 1 mata uang ke beberapa mata uang sekaligus
- Tampilan dalam bentuk tabel yang rapi
- Pilih mata uang target yang diinginkan
- Hasil ditampilkan dengan format yang mudah dibaca

## 📊 Sumber Data

Data nilai tukar mata uang diambil dari **International Monetary Fund (IMF)** untuk periode Desember 2025:
- **Sumber:** IMF Representative Exchange Rates
- **URL:** https://www.imf.org/external/np/fin/data/rms_mth.aspx
- **Periode Data:** Desember 2025
- **Jumlah Mata Uang:** 40+ mata uang dunia
- **Format:** JSON (dikonversi dari data IMF)

### Mata Uang yang Tersedia

Aplikasi mendukung 40+ mata uang utama dunia termasuk:
- USD (US Dollar) - Mata uang dasar
- EUR (Euro)
- GBP (British Pound)
- JPY (Japanese Yen)
- CNY (Chinese Yuan)
- IDR (Indonesian Rupiah)
- AUD (Australian Dollar)
- CAD (Canadian Dollar)
- SGD (Singapore Dollar)
- MYR (Malaysian Ringgit)
- THB (Thai Baht)
- Dan banyak lagi...

## 🛠️ Teknologi yang Digunakan

### Package Python
- **tkinter** - GUI framework (built-in Python)
- **json** - Parsing dan handling data JSON
- **datetime** - Menampilkan timestamp
- **typing** - Type hints untuk code quality

### Struktur Package
```
currency_converter/
├── data/
│   └── imf_rates_2025.json    # Data nilai tukar dari IMF
├── converter.py                # Module fungsi konversi
├── main.py                     # Program utama dengan GUI
├── README.md                   # Dokumentasi ini
└── requirements.txt            # Dependencies
```

## 📦 Instalasi

### Prasyarat
- Python 3.7 atau lebih tinggi
- pip (Python package manager)

### Langkah Instalasi

1. **Clone atau download proyek ini**
```bash
cd currency_converter
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Jalankan aplikasi**
```bash
python main.py
```

## 💻 Cara Penggunaan

### 1. Konversi Dasar
1. Pilih mata uang asal dari dropdown pertama
2. Pilih mata uang tujuan dari dropdown kedua
3. Masukkan jumlah yang ingin dikonversi
4. Klik tombol "Convert" atau tekan Enter
5. Hasil akan ditampilkan beserta rate yang digunakan

### 2. Swap Mata Uang
- Klik tombol "⇄ Swap" untuk menukar posisi mata uang asal dan tujuan
- Input amount akan otomatis dikonversi

### 3. History
- Setiap konversi akan tersimpan di panel History
- Klik "Clear History" untuk menghapus semua riwayat

### 4. Multi-Currency Calculator
1. Buka tab "Multi-Currency Calculator"
2. Pilih mata uang asal
3. Masukkan jumlah
4. Pilih mata uang target yang diinginkan (bisa multiple)
5. Klik "Calculate" untuk melihat hasil dalam tabel

## 🧮 Algoritma & Function

### Function Utama di `converter.py`

#### 1. `load_exchange_rates(file_path: str) -> dict`
- **Deskripsi:** Membaca dan memuat data nilai tukar dari file JSON
- **Parameter:** Path ke file JSON
- **Return:** Dictionary berisi data nilai tukar
- **Error Handling:** FileNotFoundError, JSONDecodeError

#### 2. `get_available_currencies(rates_data: dict) -> list`
- **Deskripsi:** Mendapatkan daftar semua mata uang yang tersedia
- **Parameter:** Dictionary data nilai tukar
- **Return:** List sorted dari kode mata uang
- **Algoritma:** Ekstraksi keys dari dictionary dan sorting

#### 3. `convert_currency(amount: float, from_curr: str, to_curr: str, rates: dict) -> tuple`
- **Deskripsi:** Melakukan konversi mata uang
- **Parameter:** 
  - amount: Jumlah uang yang akan dikonversi
  - from_curr: Kode mata uang asal
  - to_curr: Kode mata uang tujuan
  - rates: Dictionary nilai tukar
- **Return:** Tuple (hasil_konversi, rate_yang_digunakan)
- **Algoritma:** 
  ```
  1. Jika from_curr == to_curr, return amount
  2. Konversi from_curr ke USD (base currency)
  3. Konversi USD ke to_curr
  4. Return hasil dan rate
  ```

#### 4. `get_currency_name(currency_code: str, rates_data: dict) -> str`
- **Deskripsi:** Mendapatkan nama lengkap mata uang
- **Parameter:** Kode mata uang (3 huruf)
- **Return:** Nama lengkap mata uang

#### 5. `format_currency(amount: float) -> str`
- **Deskripsi:** Format angka menjadi format mata uang dengan separator
- **Parameter:** Jumlah uang dalam float
- **Return:** String dengan format yang rapi (contoh: "1,234,567.89")

#### 6. `validate_amount(amount_str: str) -> tuple`
- **Deskripsi:** Validasi input jumlah uang
- **Parameter:** String input dari user
- **Return:** Tuple (is_valid: bool, amount: float, error_message: str)
- **Validasi:** Harus angka positif, tidak boleh kosong

### GUI Components di `main.py`

#### Class `CurrencyConverterGUI`
Main class yang mengelola seluruh GUI aplikasi

**Methods:**
- `__init__()` - Inisialisasi GUI dan load data
- `setup_ui()` - Setup layout dan widgets
- `create_converter_tab()` - Tab konversi dasar
- `create_multi_currency_tab()` - Tab kalkulator multi-currency
- `perform_conversion()` - Handler untuk tombol Convert
- `swap_currencies()` - Handler untuk tombol Swap
- `add_to_history()` - Menambah entry ke history
- `clear_history()` - Menghapus semua history
- `calculate_multi_currency()` - Kalkulasi multi-currency

## 🎓 Konsep Pemrograman yang Diterapkan

### 1. **Functions (Fungsi)**
- Modularisasi kode dengan functions
- Parameter dan return values
- Type hints untuk clarity
- Error handling dengan try-except

### 2. **Packages & Modules**
- Import built-in packages (tkinter, json, datetime)
- Custom module (converter.py)
- Namespace management

### 3. **Data Structures**
- Dictionary untuk menyimpan rates
- List untuk history dan currency options
- Tuple untuk return multiple values

### 4. **File Handling**
- Membaca file JSON
- Error handling untuk file operations
- Path management

### 5. **Object-Oriented Programming**
- Class untuk GUI management
- Methods dan attributes
- Encapsulation

### 6. **GUI Programming**
- Event handling (button clicks, key press)
- Widget management (Entry, Button, Combobox, etc.)
- Layout dengan grid/pack

### 7. **Input Validation**
- Validasi tipe data
- Error messages yang informatif
- User-friendly feedback

## 🐛 Troubleshooting

### Problem: ModuleNotFoundError
**Solusi:** Install package yang missing
```bash
pip install -r requirements.txt
```

### Problem: FileNotFoundError untuk data JSON
**Solusi:** 
- Pastikan file `imf_rates_2025.json` ada di folder `data/`
- Cek path relatif file

### Problem: GUI tidak muncul
**Solusi:**
- Pastikan tkinter ter-install (built-in di Python)
- Untuk Linux: `sudo apt-get install python3-tk`

## 👨‍💻 Informasi Pembuat

**Proyek:** Konversi Mata Uang 2025  

**Tim:** PBL-TRPL103-AM3
**Ketua Tim:**  4342511022 -  Wilson  Anderson 
**Anggota Tim:**   
1. 4342511002 - Muhammad Rafly Rizky Wahyudi 
2. 4342511006 - Satria  Andhika
3. 4342511015 - Anthony  Koh Blezynsky 
4. 4342511018 – Rizki Aldian Purba 
5. 4342511026 - Muhammad Sultan Ibrahim

**Mata Kuliah:** Algoritma & Pemrograman  
**Bahasa:** Python 3.x  
**Framework:** Tkinter  
**Tanggal:** 21 Desember 2025

## 📄 Lisensi

Proyek ini dibuat untuk keperluan edukatif/akademik.

---

**Selamat menggunakan Currency Converter! 💱**

