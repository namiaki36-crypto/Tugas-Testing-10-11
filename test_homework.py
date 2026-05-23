import pytest
from homework import calculate_average, find_max, count_vowels, is_prime

# ============================================================
# 1. test_calculate_average()
# ============================================================

def test_calculate_average():
    # Normal list
    assert calculate_average([1, 2, 3, 4, 5]) == 3.0

    # Empty list
    assert calculate_average([]) == 0

    # List with one number
    assert calculate_average([7]) == 7.0

    # List with negative numbers
    assert calculate_average([-4, -2, 0, 2, 4]) == 0.0

    print("Testing Skenario 1 Berhasil")

# ============================================================
# 2. test_find_max()
# ============================================================

def test_find_max():
    # Normal list
    assert find_max([3, 1, 4, 1, 5, 9, 2, 6]) == 9

    # Empty list
    assert find_max([]) is None

    # List with negative numbers
    assert find_max([-10, -3, -7, -1]) == -1

    print("Testing Skenario 2 Berhasil")

# ============================================================
# 3. test_count_vowels()
# ============================================================

def test_count_vowels():
    # "nihao" → i,a,o = 3 vokal
    assert count_vowels("nihao") == 3

    # "NiHaoMa" → N,H,M = konsonan; i,a,o,a = 4 vokal
    assert count_vowels("NiHaoMa") == 4

    # "hahihuheho" → a,i,u,e,o = 5 vokal
    assert count_vowels("hahihuheho") == 5

    # "" → string kosong → 0
    assert count_vowels("") == 0

    # "aiueoAIEOU" → semua vokal → 10
    assert count_vowels("aiueoAIEOU") == 10

    print("Testing Skenario 3 Berhasil")

# ============================================================
# 4. test_is_prime() - Parametrize Test
# ============================================================

@pytest.mark.parametrize("n, expected", [
    (2,  True),   # prima terkecil
    (3,  True),   # prima
    (4,  False),  # 4 = 2x2
    (17, True),   # prima
    (1,  False),  # 1 bukan prima
    (0,  False),  # 0 bukan prima
    (-2, False),  # negatif bukan prima
    (-5, False),  # negatif bukan prima
])
def test_is_prime(n, expected):
    assert is_prime(n) == expected
