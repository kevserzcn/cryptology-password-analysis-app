import random

TURKISH_ALPHABET = 'abcçdefgğhıijklmnoöprsştuüvyzx'  
# 5x6 matris
MATRIX_ROWS = 6
MATRIX_COLS = 5
STANDARD_KEY = 'xniğkzydsöctpbhuvjflgüarçmşeoı'

# Alfabe oluşturma fonksiyonu
def create_alphabet(start_char, end_char):
    alphabet = []
    for char in range(ord(start_char), ord(end_char)+1):
        alphabet.append(chr(char))
    return alphabet

# Matris oluşturma fonksiyonu
def create_matrix(alphabet, rows, cols):
    return [list(alphabet[i*cols:(i+1)*cols]) for i in range(rows)]

# Kullanıcı girişini şifreleme fonksiyonu
def encrypt_message(message, orig_matrix, key_matrix):
    encrypted = ""
    
    # İndeks hatalarını önlemek için metin uzunluğunu kontrol et
    if len(message) < 2:
        # Eğer metin çok kısaysa, 'x' ekleyerek tamamla
        message = message.ljust(2, 'x')
    
    for i in range(0, len(message), 2):
        # Son karakterin kontrolü
        if i + 1 >= len(message):
            message += 'x'
            
        a, b = message[i], message[i+1]
        
        r1, c1 = -1, -1
        r2, c2 = -1, -1
        
        # İlk karakter için matris pozisyonunu bul
        for r in range(len(orig_matrix)):
            if a in orig_matrix[r]:
                r1 = r
                c1 = orig_matrix[r].index(a)
                break
        
        # İkinci karakter için matris pozisyonunu bul
        for r in range(len(orig_matrix)):
            if b in orig_matrix[r]:
                r2 = r
                c2 = orig_matrix[r].index(b)
                break
        
        # Eğer karakterler matriste bulunamazsa, varsayılan bir karakter kullan
        if r1 == -1 or c1 == -1:
            r1, c1 = 0, 0  # İlk karakter yerine matrisin ilk elemanını kullan
        if r2 == -1 or c2 == -1:
            r2, c2 = 0, 0  # İkinci karakter yerine matrisin ilk elemanını kullan
            
        encrypted += key_matrix[r1][c2] + key_matrix[r2][c1]
        
    return encrypted

def decrypt_message(cipher, orig_matrix, key_matrix):
    decrypted = ""
    
    # İndeks hatalarını önlemek için metin uzunluğunu kontrol et
    if len(cipher) < 2:
        return ""  # Çok kısa şifrelenmiş metin
    
    for i in range(0, len(cipher), 2):
        # Son karakter kontrolü
        if i + 1 >= len(cipher):
            break
            
        a, b = cipher[i], cipher[i+1]
        
        r1, c1 = -1, -1
        r2, c2 = -1, -1
        
        # İlk karakter için matris pozisyonunu bul
        for r in range(len(key_matrix)):
            if a in key_matrix[r]:
                r1 = r
                c1 = key_matrix[r].index(a)
                break
        
        # İkinci karakter için matris pozisyonunu bul
        for r in range(len(key_matrix)):
            if b in key_matrix[r]:
                r2 = r
                c2 = key_matrix[r].index(b)
                break
        
        # Eğer karakterler matriste bulunamazsa, varsayılan bir karakter kullan
        if r1 == -1 or c1 == -1 or r2 == -1 or c2 == -1:
            continue  # Bulunamayan karakterleri atla
            
        decrypted += orig_matrix[r1][c2] + orig_matrix[r2][c1]
        
    return decrypted

def encrypt(message):
    message = message.replace(" ", "")
    message = ''.join([c for c in message.lower() if c in TURKISH_ALPHABET])
    
    # Boş metin kontrolü
    if not message:
        return ""
        
    if len(message) % 2 != 0:
        message += 'x'
        
    orig_matrix = create_matrix(TURKISH_ALPHABET, MATRIX_ROWS, MATRIX_COLS)
    key_matrix = create_matrix(STANDARD_KEY, MATRIX_ROWS, MATRIX_COLS)
    return encrypt_message(message, orig_matrix, key_matrix)

def decrypt(cipher):
    # Remove spaces and convert to lowercase
    cipher = cipher.replace(" ", "")
    cipher = cipher.lower()
    
    # Boş metin kontrolü
    if not cipher:
        return ""
    
    # Türkçe alfabeye ait olmayan karakterleri filtrele
    cipher = ''.join([c for c in cipher if c in STANDARD_KEY])
    
    # Şifreli metnin uzunluğu çift değilse son karakteri at
    if len(cipher) % 2 != 0:
        cipher = cipher[:-1]
    
    orig_matrix = create_matrix(TURKISH_ALPHABET, MATRIX_ROWS, MATRIX_COLS)
    key_matrix = create_matrix(STANDARD_KEY, MATRIX_ROWS, MATRIX_COLS)
    return decrypt_message(cipher, orig_matrix, key_matrix)

# Eski ana kodu kaldırdım, UI ile uyumlu hale getirdim.
