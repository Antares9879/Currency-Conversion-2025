"""
Test Script untuk Currency Converter
Script ini untuk test fungsi-fungsi sebelum run GUI
"""

import converter
import os


def test_load_data():
    """Test loading data dari JSON file."""
    print("=" * 50)
    print("TEST 1: Loading Data")
    print("=" * 50)
    
    try:
        data_path = os.path.join("data", "imf_rates_2025.json")
        data = converter.load_exchange_rates(data_path)
        print("✓ Data loaded successfully!")
        print(f"  Source: {data['metadata']['source']}")
        print(f"  Date: {data['metadata']['date']}")
        print(f"  Total currencies: {len(data['rates'])}")
        return data
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return None


def test_get_currencies(data):
    """Test mendapatkan list mata uang."""
    print("\n" + "=" * 50)
    print("TEST 2: Get Available Currencies")
    print("=" * 50)
    
    currencies = converter.get_available_currencies(data)
    print(f"✓ Found {len(currencies)} currencies")
    print(f"  First 10: {', '.join(currencies[:10])}")
    return currencies


def test_currency_info(data):
    """Test mendapatkan info mata uang."""
    print("\n" + "=" * 50)
    print("TEST 3: Get Currency Information")
    print("=" * 50)
    
    test_currencies = ["USD", "EUR", "GBP", "IDR", "JPY"]
    
    for curr in test_currencies:
        if curr in data['rates']:
            name = converter.get_currency_name(curr, data)
            symbol = converter.get_currency_symbol(curr, data)
            rate = data['rates'][curr]['rate']
            print(f"  {curr}: {name} ({symbol}) - Rate: {rate}")
        else:
            print(f"  {curr}: Not found in data")


def test_validation():
    """Test validasi input amount."""
    print("\n" + "=" * 50)
    print("TEST 4: Input Validation")
    print("=" * 50)
    
    test_cases = [
        ("100", True, "Valid positive number"),
        ("1000.50", True, "Valid decimal number"),
        ("-50", False, "Negative number"),
        ("abc", False, "Non-numeric input"),
        ("", False, "Empty input"),
        ("0", False, "Zero value"),
        ("1000000000000", False, "Too large (> 1 trillion)")
    ]
    
    for input_val, expected_valid, description in test_cases:
        is_valid, amount, error = converter.validate_amount(input_val)
        status = "✓" if is_valid == expected_valid else "✗"
        print(f"  {status} {description}: '{input_val}'")
        if not is_valid:
            print(f"      Error: {error}")


def test_conversions(data):
    """Test konversi mata uang."""
    print("\n" + "=" * 50)
    print("TEST 5: Currency Conversions")
    print("=" * 50)
    
    test_cases = [
        (100, "USD", "EUR", "USD to EUR"),
        (100, "USD", "IDR", "USD to IDR"),
        (1000, "EUR", "JPY", "EUR to JPY"),
        (50000, "IDR", "USD", "IDR to USD"),
        (100, "USD", "USD", "USD to USD (same currency)")
    ]
    
    for amount, from_curr, to_curr, description in test_cases:
        try:
            result, rate = converter.convert_currency(amount, from_curr, to_curr, data)
            from_symbol = converter.get_currency_symbol(from_curr, data)
            to_symbol = converter.get_currency_symbol(to_curr, data)
            
            print(f"\n  {description}:")
            print(f"    {from_symbol}{converter.format_currency(amount)} {from_curr} = " 
                  f"{to_symbol}{converter.format_currency(result)} {to_curr}")
            print(f"    Rate: 1 {from_curr} = {converter.format_currency(rate, 4)} {to_curr}")
        except Exception as e:
            print(f"  ✗ {description}: Error - {e}")


def test_multi_currency(data):
    """Test multi-currency conversion."""
    print("\n" + "=" * 50)
    print("TEST 6: Multi-Currency Conversion")
    print("=" * 50)
    
    amount = 1000
    from_curr = "USD"
    targets = ["EUR", "GBP", "JPY", "IDR", "SGD"]
    
    print(f"\n  Converting {amount} {from_curr} to multiple currencies:")
    print("-" * 50)
    
    results = converter.multi_currency_convert(amount, from_curr, targets, data)
    
    for curr, (result, rate) in results.items():
        symbol = converter.get_currency_symbol(curr, data)
        name = converter.get_currency_name(curr, data)
        print(f"  {curr:4s} | {name:25s} | {symbol}{converter.format_currency(result):>15s}")


def test_formatting():
    """Test format currency."""
    print("\n" + "=" * 50)
    print("TEST 7: Number Formatting")
    print("=" * 50)
    
    test_numbers = [
        (1234.56, 2, "Standard decimal"),
        (1234567.89, 2, "Large number with decimals"),
        (0.8526, 4, "Small decimal with 4 places"),
        (1000000, 2, "Round million"),
        (99.9, 2, "Small with decimal")
    ]
    
    for number, decimals, description in test_numbers:
        formatted = converter.format_currency(number, decimals)
        print(f"  {description:30s}: {number:>15.4f} → {formatted:>15s}")


def run_all_tests():
    """Run semua test."""
    print("\n" + "🧪 " + "=" * 48)
    print("   CURRENCY CONVERTER - TEST SUITE")
    print("=" * 50 + "\n")
    
    # Test 1: Load data
    data = test_load_data()
    if not data:
        print("\n❌ Cannot proceed without data. Please check your JSON file.")
        return
    
    # Test 2-7
    test_get_currencies(data)
    test_currency_info(data)
    test_validation()
    test_conversions(data)
    test_multi_currency(data)
    test_formatting()
    
    # Summary
    print("\n" + "=" * 50)
    print("✅ ALL TESTS COMPLETED!")
    print("=" * 50)
    print("\nJika semua test berhasil, Anda siap run GUI:")
    print("  python main.py")
    print()


if __name__ == "__main__":
    run_all_tests()