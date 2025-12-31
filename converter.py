"""
Currency Converter Module
Module ini berisi semua fungsi untuk konversi mata uang
Proyek: Konversi Mata Uang Dunia 2025
Mata Kuliah: Algoritma & Pemrograman
"""

import json
from typing import Dict, List, Tuple, Optional


def load_exchange_rates(file_path: str) -> Dict:
    """
    Membaca dan memuat data nilai tukar dari file JSON.
    
    Args:
        file_path: Path ke file JSON yang berisi data nilai tukar
        
    Returns:
        Dictionary berisi semua data nilai tukar
        
    Raises:
        FileNotFoundError: Jika file tidak ditemukan
        json.JSONDecodeError: Jika format JSON tidak valid
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        raise FileNotFoundError(f"File '{file_path}' tidak ditemukan. Pastikan file data ada di lokasi yang benar.")
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"Format JSON tidak valid: {e}", e.doc, e.pos)


def get_available_currencies(rates_data: Dict) -> List[str]:
    """
    Mendapatkan daftar semua mata uang yang tersedia.
    
    Args:
        rates_data: Dictionary data nilai tukar dari JSON
        
    Returns:
        List mata uang yang sudah diurutkan (sorted)
        
    Algorithm:
        1. Ekstrak semua keys dari dictionary rates
        2. Convert ke list
        3. Sort secara alfabetis
        4. Return hasil
    """
    if 'rates' not in rates_data:
        return []
    
    currencies = list(rates_data['rates'].keys())
    currencies.sort()
    return currencies


def get_currency_name(currency_code: str, rates_data: Dict) -> str:
    """
    Mendapatkan nama lengkap mata uang dari kode.
    
    Args:
        currency_code: Kode mata uang 3 huruf (contoh: USD, EUR)
        rates_data: Dictionary data nilai tukar
        
    Returns:
        Nama lengkap mata uang, atau kode jika tidak ditemukan
        
    Example:
        get_currency_name("USD", data) -> "United States Dollar"
    """
    try:
        return rates_data['rates'][currency_code]['name']
    except KeyError:
        return currency_code


def get_currency_symbol(currency_code: str, rates_data: Dict) -> str:
    """
    Mendapatkan symbol mata uang dari kode.
    
    Args:
        currency_code: Kode mata uang 3 huruf
        rates_data: Dictionary data nilai tukar
        
    Returns:
        Symbol mata uang, atau kode jika tidak ada symbol
        
    Example:
        get_currency_symbol("USD", data) -> "$"
    """
    try:
        return rates_data['rates'][currency_code]['symbol']
    except KeyError:
        return currency_code


def convert_currency(amount: float, from_currency: str, to_currency: str, rates_data: Dict) -> Tuple[float, float]:
    """
    Melakukan konversi mata uang.
    
    Args:
        amount: Jumlah uang yang akan dikonversi
        from_currency: Kode mata uang asal
        to_currency: Kode mata uang tujuan
        rates_data: Dictionary data nilai tukar
        
    Returns:
        Tuple berisi (hasil_konversi, rate_yang_digunakan)
        
    Algorithm:
        1. Jika mata uang sama, return amount tanpa konversi
        2. Ambil rate dari mata uang asal (from_rate)
        3. Ambil rate dari mata uang tujuan (to_rate)
        4. Konversi amount ke USD: amount_in_usd = amount / from_rate
        5. Konversi USD ke mata uang tujuan: result = amount_in_usd * to_rate
        6. Hitung rate: rate = to_rate / from_rate
        7. Return (result, rate)
        
    Example:
        convert_currency(100, "USD", "IDR", data)
        -> (1580000.0, 15800.0)
        
    Raises:
        ValueError: Jika mata uang tidak ditemukan
    """
    # Jika mata uang sama, tidak perlu konversi
    if from_currency == to_currency:
        return amount, 1.0
    
    # Validasi mata uang ada dalam data
    rates = rates_data['rates']
    if from_currency not in rates:
        raise ValueError(f"Mata uang '{from_currency}' tidak ditemukan dalam data.")
    if to_currency not in rates:
        raise ValueError(f"Mata uang '{to_currency}' tidak ditemukan dalam data.")
    
    # Ambil rate untuk kedua mata uang
    from_rate = rates[from_currency]['rate']
    to_rate = rates[to_currency]['rate']
    
    # Konversi: amount -> USD -> target currency
    # Karena semua rate adalah "per USD", maka konversi dulu ke USD
    amount_in_usd = amount / from_rate
    result = amount_in_usd * to_rate
    
    # Rate yang digunakan adalah perbandingan to_rate / from_rate
    conversion_rate = to_rate / from_rate
    
    return result, conversion_rate


def format_currency(amount: float, decimal_places: int = 2) -> str:
    """
    Format angka menjadi format mata uang dengan separator ribuan.
    
    Args:
        amount: Angka yang akan diformat
        decimal_places: Jumlah digit desimal (default: 2)
        
    Returns:
        String dengan format yang rapi
        
    Example:
        format_currency(1234567.89) -> "1,234,567.89"
        format_currency(1000.5, 4) -> "1,000.5000"
    """
    # Format dengan separator ribuan dan decimal places
    formatted = f"{amount:,.{decimal_places}f}"
    return formatted


def validate_amount(amount_str: str) -> Tuple[bool, Optional[float], str]:
    """
    Validasi input jumlah uang dari user.
    
    Args:
        amount_str: String input dari user
        
    Returns:
        Tuple berisi (is_valid, amount, error_message)
        - is_valid: Boolean apakah input valid
        - amount: Float nilai jika valid, None jika tidak
        - error_message: Pesan error jika tidak valid, string kosong jika valid
        
    Validation Rules:
        1. Tidak boleh kosong
        2. Harus berupa angka
        3. Harus positif (> 0)
        4. Tidak boleh terlalu besar (< 1 trillion)
        
    Example:
        validate_amount("100") -> (True, 100.0, "")
        validate_amount("-50") -> (False, None, "Jumlah harus positif")
        validate_amount("abc") -> (False, None, "Input harus berupa angka")
    """
    # Check jika kosong
    if not amount_str or amount_str.strip() == "":
        return False, None, "Jumlah tidak boleh kosong"
    
    # Check jika berupa angka
    try:
        amount = float(amount_str.replace(",", ""))
    except ValueError:
        return False, None, "Input harus berupa angka"
    
    # Check jika positif
    if amount <= 0:
        return False, None, "Jumlah harus lebih besar dari 0"
    
    # Check jika tidak terlalu besar
    if amount >= 1_000_000_000_000:  # 1 trilliun
        return False, None, "Jumlah terlalu besar (maksimal 1 trilliun)"
    
    return True, amount, ""


def get_metadata(rates_data: Dict) -> Dict:
    """
    Mendapatkan metadata dari data nilai tukar.
    
    Args:
        rates_data: Dictionary data nilai tukar
        
    Returns:
        Dictionary berisi metadata (source, date, base_currency, dll)
    """
    return rates_data.get('metadata', {})


def create_currency_display_name(currency_code: str, rates_data: Dict) -> str:
    """
    Membuat display name untuk dropdown/combobox.
    Format: "USD - United States Dollar ($)"
    
    Args:
        currency_code: Kode mata uang 3 huruf
        rates_data: Dictionary data nilai tukar
        
    Returns:
        String formatted untuk display
        
    Example:
        create_currency_display_name("USD", data) 
        -> "USD - United States Dollar ($)"
    """
    name = get_currency_name(currency_code, rates_data)
    symbol = get_currency_symbol(currency_code, rates_data)
    return f"{currency_code} - {name} ({symbol})"


def multi_currency_convert(amount: float, from_currency: str, target_currencies: List[str], rates_data: Dict) -> Dict[str, Tuple[float, float]]:
    """
    Konversi satu mata uang ke multiple mata uang sekaligus.
    Digunakan untuk fitur Multi-Currency Calculator.
    
    Args:
        amount: Jumlah uang yang akan dikonversi
        from_currency: Kode mata uang asal
        target_currencies: List kode mata uang tujuan
        rates_data: Dictionary data nilai tukar
        
    Returns:
        Dictionary dengan format:
        {
            "EUR": (hasil_konversi, rate),
            "GBP": (hasil_konversi, rate),
            ...
        }
        
    Example:
        multi_currency_convert(100, "USD", ["EUR", "IDR"], data)
        -> {
            "EUR": (85.26, 0.8526),
            "IDR": (1580000.0, 15800.0)
        }
    """
    results = {}
    
    for target_currency in target_currencies:
        try:
            result, rate = convert_currency(amount, from_currency, target_currency, rates_data)
            results[target_currency] = (result, rate)
        except ValueError as e:
            # Jika ada error, skip currency tersebut
            print(f"Error converting to {target_currency}: {e}")
            continue
    
    return results


# Testing function (untuk development saja)
if __name__ == "__main__":
    # Test basic functions
    print("Testing Currency Converter Module...")
    
    # Test data dummy
    test_data = {
        "metadata": {
            "source": "IMF",
            "date": "December 2025"
        },
        "rates": {
            "USD": {"name": "US Dollar", "rate": 1.0, "symbol": "$"},
            "EUR": {"name": "Euro", "rate": 0.85, "symbol": "€"},
            "IDR": {"name": "Indonesian Rupiah", "rate": 15800.0, "symbol": "Rp"}
        }
    }
    
    # Test conversion
    result, rate = convert_currency(100, "USD", "IDR", test_data)
    print(f"100 USD = {format_currency(result)} IDR (rate: {rate})")
    
    # Test validation
    is_valid, amount, error = validate_amount("100.50")
    print(f"Validation: {is_valid}, Amount: {amount}, Error: {error}")
    
    print("Module testing completed!")