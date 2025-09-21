def encrypt(text, key):
    # Remove spaces
    text = text.replace(" ", "")
    
    # Convert to lowercase
    text = text.lower()
    
    # Türkçe alfabedeki geçerli karakterleri tanımla
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    
    # Sadece geçerli karakterleri koru
    text = ''.join([char for char in text if char in valid_chars])
    
    # Save the original text
    original_text = text
    
    # Use cleaned text for encryption
    cleaned_text = original_text
    
    # If there's no alphabet characters, return the original text
    if not cleaned_text:
        return original_text
    
    # Apply the transposition encryption on cleaned text
    chunks = [cleaned_text[i:i + key] for i in range(0, len(cleaned_text), key)]
    
    # Eğer son parça anahtar uzunluğundan kısa ise 'a' karakteri ile doldurulur
    last_chunk_len = len(chunks[-1])
    if last_chunk_len < key:
        chunks[-1] += 'a' * (key - last_chunk_len)
    
    # Şifrelenmiş metni oluşturur
    encrypted_text = ''
    for i in range(key):
        for chunk in chunks:
            if i < len(chunk):
                encrypted_text += chunk[i]
    
    return encrypted_text

def decrypt(encrypted_text, key):
    # Remove spaces
    encrypted_text = encrypted_text.replace(" ", "")
    
    # Convert to lowercase
    encrypted_text = encrypted_text.lower()
    
    # Türkçe alfabedeki geçerli karakterleri tanımla
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    
    # Sadece geçerli karakterleri koru
    encrypted_text = ''.join([char for char in encrypted_text if char in valid_chars])
    
    # Save the original text
    original_text = encrypted_text
    
    # Use cleaned text for decryption
    cleaned_text = original_text
    
    # If there's no alphabet characters, return the original text
    if not cleaned_text:
        return original_text
    
    # Calculate matrix dimensions
    rows = len(cleaned_text) // key
    if len(cleaned_text) % key != 0:
        rows += 1
    
    # Matrisi oluştur
    matrix = [[''] * key for _ in range(rows)]
    
    # Şifreli metni matrise yerleştir
    index = 0
    for i in range(key):
        for j in range(rows):
            if index < len(cleaned_text):
                matrix[j][i] = cleaned_text[index]
                index += 1
    
    # Matrisi satır satır okuyarak orijinal metni elde et
    decrypted_text = ''
    for row in matrix:
        decrypted_text += ''.join(row)
    
    # Son kısımdaki 'a' karakterlerini kaldır
    decrypted_text = decrypted_text.rstrip('a')
    
    return decrypted_text

def main():
    choice = input("Enter 'e' to encrypt or 'd' to decrypt: ")
    if choice == 'e':
        text = input("Enter the text to encrypt: ")
        key = int(input("Enter the key (number of columns): "))
        encrypted_text = encrypt(text, key)
        print("Encrypted Text:", encrypted_text)
    elif choice == 'd':
        encrypted_text = input("Enter the encrypted text: ")
        key = int(input("Enter the key (number of columns): "))
        decrypted_text = decrypt(encrypted_text, key)
        print("Decrypted Text:", decrypted_text)
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
