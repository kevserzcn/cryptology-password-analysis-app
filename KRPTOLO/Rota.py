def rotate_matrix(input_str, key):
    # Matris boyutlarını hesapla
    rows = -(-len(input_str) // key)  # Yukarıya yuvarlamak için -(-x // y) kullanılır.
    cols = key

    # Matrisi oluştur
    matrix = [[''] * cols for _ in range(rows)]

    # Matrise harfleri yerleştir
    index = 0
    for i in range(rows):
        for j in range(cols):
            if index < len(input_str):
                matrix[i][j] = input_str[index]
                index += 1
            else:
                break

    # Rota algoritmasını uygula
    result = []
    visited = set()
    i = j = 0
    direction = 0  # 0: sağa, 1: aşağı, 2: sola, 3: yukarı

    while len(result) < len(input_str):
        # Eğer kordinat ziyaret edilmediyse
        if (i, j) not in visited:
            result.append(matrix[i][j])
            visited.add((i, j))
        else:
            break

        # Sağa git
        if direction == 0:
            if j + 1 < cols and (i, j + 1) not in visited:
                j += 1
            else:
                direction = 1
                i += 1
        # Aşağı git
        elif direction == 1:
            if i + 1 < rows and (i + 1, j) not in visited:
                i += 1
            else:
                direction = 2
                j -= 1
        # Sola git
        elif direction == 2:
            if j - 1 >= 0 and (i, j - 1) not in visited:
                j -= 1
            else:
                direction = 3
                i -= 1
        # Yukarı git
        elif direction == 3:
            if i - 1 >= 0 and (i - 1, j) not in visited:
                i -= 1
            else:
                direction = 0
                j += 1

    return result, matrix

def rota_encrypt(text, key):
    # Remove spaces and convert to lowercase
    text = text.replace(" ", "")
    text = text.lower()
    
    # Türkçe alfabedeki geçerli karakterleri tanımla
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    
    # Sadece geçerli karakterleri koru
    text = ''.join([char for char in text if char in valid_chars])
    
    # Metin boşsa boş string döndür
    if not text:
        return ""
    
    # Matris boyutlarını hesapla
    cols = key
    rows = -(-len(text) // cols)  # Ceiling division
    
    # Matrise metni yerleştir (satır satır)
    matrix = [['' for _ in range(cols)] for _ in range(rows)]
    
    # Metni matrise yerleştir
    index = 0
    for i in range(rows):
        for j in range(cols):
            if index < len(text):
                matrix[i][j] = text[index]
                index += 1
            else:
                matrix[i][j] = 'x'  # Boş kalan yerleri doldur
    
    # Şifrelenmiş metni oluştur (sütun sütun oku)
    encrypted_text = ""
    for j in range(cols):
        for i in range(rows):
            if matrix[i][j] != 'x':
                encrypted_text += matrix[i][j]
    
    return encrypted_text

def rota_decrypt(cipher, key):
    # Remove spaces and convert to lowercase
    cipher = cipher.replace(" ", "")
    cipher = cipher.lower()
    
    # Türkçe alfabedeki geçerli karakterleri tanımla
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    
    # Sadece geçerli karakterleri koru
    cipher = ''.join([char for char in cipher if char in valid_chars])
    
    # Metin boşsa boş string döndür
    if not cipher:
        return ""
    
    # Matris boyutlarını hesapla
    cols = key
    rows = -(-len(cipher) // cols)  # Ceiling division
    
    # Toplam karakter sayısını hesapla
    total_chars = len(cipher)
    
    # Sütunların dolu karakter sayılarını hesapla
    chars_per_col = [rows if j < total_chars % cols or total_chars % cols == 0 else rows - 1 
                    for j in range(cols)]
    
    # Sütunların başlangıç indekslerini hesapla
    col_starts = [sum(chars_per_col[:j]) for j in range(cols)]
    
    # Matrise şifreli metni yerleştir (sütun sütun)
    matrix = [['' for _ in range(cols)] for _ in range(rows)]
    
    for j in range(cols):
        col_start = col_starts[j]
        col_len = chars_per_col[j]
        
        for i in range(col_len):
            if col_start + i < len(cipher):
                matrix[i][j] = cipher[col_start + i]
    
    # Orijinal metni oluştur (satır satır oku)
    decrypted_text = ""
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] and matrix[i][j] != 'x':
                decrypted_text += matrix[i][j]
    
    return decrypted_text

# UI için kullanılacak fonksiyonlar
def encrypt(text, key):
    return rota_encrypt(text, key)

def decrypt(cipher, key):
    return rota_decrypt(cipher, key)
