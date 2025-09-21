import numpy as np
from math import gcd
import random
from sympy import Matrix

TURKISH_ALPHABET = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
ALPHABET_LEN = len(TURKISH_ALPHABET)

def char_to_index(c):
    return TURKISH_ALPHABET.find(c)

def index_to_char(i):
    return TURKISH_ALPHABET[i % ALPHABET_LEN]

def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def text_to_matrix(text, n):
    """Metni matrise dönüştürme"""
    # Büyük İ harfi için özel işlem
    processed_text = ""
    for char in text:
        if char == 'İ':
            processed_text += 'I'  # İ -> I (TURKISH_ALPHABET'deki karşılığı)
        else:
            processed_text += char
    
    # Metni işleme
    processed_text = processed_text.upper().replace(" ", "")
    # Sadece alfabedeki harfleri al
    processed_text = ''.join([c for c in processed_text if c in TURKISH_ALPHABET])
    
    # Eğer metin boşsa boş matris döndür
    if not processed_text:
        return np.array([]).reshape(0, n)
    
    if len(processed_text) % n != 0:
        processed_text += "X" * (n - len(processed_text) % n)
    
    # Her karakteri sayıya çevirme (A=0, B=1, ...)
    numbers = [char_to_index(c) for c in processed_text]
    
    # Matris oluşturma
    matrix = np.array(numbers).reshape(-1, n)
    return matrix

def matrix_to_text(matrix):
    """Matrisi metne dönüştürme"""
    text = ""
    for row in matrix:
        for num in row:
            text += index_to_char(int(num))
    return text

def preserve_case(original, encrypted):
    """Şifrelenmiş metindeki tüm karakterleri küçük harfe çevirir"""
    return encrypted.lower()

def hill_encrypt(plaintext, key_matrix):
    """Hill şifreleme"""
    n = len(key_matrix)
    
    # Metni küçük harfe çevir
    plaintext = plaintext.lower()
    
    # Boş metin kontrolü
    if not plaintext:
        return ""
    
    # Özel karakter 'İ' işlemi
    plaintext = plaintext.replace('İ', 'i')
    
    try:
        plaintext_matrix = text_to_matrix(plaintext, n)
        if plaintext_matrix.size == 0:
            return ""  # Geçerli karakter yoksa boş string döndür
            
        ciphertext_matrix = np.dot(plaintext_matrix, key_matrix) % ALPHABET_LEN
        encrypted = matrix_to_text(ciphertext_matrix)
        return preserve_case(plaintext, encrypted)
    except Exception as e:
        print(f"Encryption error: {e}")
        return ""  # Herhangi bir hata durumunda boş string döndür

def hill_decrypt(ciphertext, key_matrix):
    """Hill şifre çözme"""
    n = len(key_matrix)
    
    # Metni küçük harfe çevir
    ciphertext = ciphertext.lower()
    
    # Boş metin kontrolü
    if not ciphertext:
        return ""
        
    # Özel karakter 'İ' işlemi
    ciphertext = ciphertext.replace('İ', 'i')
    
    try:
        key_matrix_mod = Matrix(key_matrix.tolist())
        key_matrix_inv_mod = key_matrix_mod.inv_mod(ALPHABET_LEN)
        key_matrix_inv = np.array(key_matrix_inv_mod).astype(int)
        
        ciphertext_matrix = text_to_matrix(ciphertext, n)
        if ciphertext_matrix.size == 0:
            return ""  # Geçerli karakter yoksa boş string döndür
            
        plaintext_matrix = np.dot(ciphertext_matrix, key_matrix_inv) % ALPHABET_LEN
        decrypted = matrix_to_text(plaintext_matrix)
        return preserve_case(ciphertext, decrypted)
    except Exception as e:
        print(f"Decryption error: {e}")
        return ""  # Herhangi bir hata durumunda boş string döndür

def generate_valid_key_matrix(n, mod=ALPHABET_LEN):
    """Determinantı mod ile aralarında asal olan geçerli bir anahtar matrisi üretir."""
    while True:
        matrix = np.random.randint(0, mod, size=(n, n))
        det = int(round(np.linalg.det(matrix))) % mod
        if gcd(det, mod) == 1:
            return matrix

# Örnek kullanım
if __name__ == "__main__":
    # 2x2 örnek anahtar matrisi
    key = np.array([[6, 24], [13, 16]])
    
    plaintext = "HELLO"
    print(f"Orijinal metin: {plaintext}")
    
    # Şifreleme
    ciphertext = hill_encrypt(plaintext, key)
    print(f"Şifrelenmiş metin: {ciphertext}")
    
    # Şifre çözme
    decrypted = hill_decrypt(ciphertext, key)
    print(f"Çözülmüş metin: {decrypted}") 