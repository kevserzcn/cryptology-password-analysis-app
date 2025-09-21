def Zigzag_encode(text, key):
    if key == 1:  # Eğer sadece 1 satır varsa, metin doğrudan döndürülür
        return text

    # Remove spaces
    text = text.replace(" ", "")
    
    # Convert to lowercase, handling special case for İ
    text_lower = ''
    for char in text:
        if char == 'İ':  # Özel durum: İ harfi
            text_lower += 'i'
        else:
            text_lower += char.lower()
    
    # Türkçe alfabedeki geçerli karakterleri tanımla
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    
    # Sadece geçerli karakterleri koru
    filtered_text = ''.join([char for char in text_lower if char in valid_chars])
    
    # Use the filtered text
    original_text = filtered_text
    cleaned_text = original_text
    
    # If there's no alphabet characters, return the original text
    if not cleaned_text:
        return ""
    
    # Matris oluştur
    matrix = [['' for _ in range(len(cleaned_text))] for _ in range(key)]
    
    # Zigzag desenine göre metni matrise yerleştir
    row, direction = 0, 1
    for i in range(len(cleaned_text)):
        matrix[row][i] = cleaned_text[i]
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction
    
    # Matristen şifrelenmiş metni oluştur
    encoded_text = ''
    for i in range(key):
        for j in range(len(cleaned_text)):
            if matrix[i][j] != '':
                encoded_text += matrix[i][j]
    
    return encoded_text

def Zigzag_decode(encoded_text, key):
    if key == 1:  # Eğer sadece 1 satır varsa, metin doğrudan döndürülür
        return encoded_text

    # Remove spaces
    encoded_text = encoded_text.replace(" ", "")
    
    # Convert to lowercase
    encoded_text = encoded_text.lower()
    
    # Türkçe alfabedeki geçerli karakterleri tanımla
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    
    # Sadece geçerli karakterleri koru
    filtered_text = ''.join([char for char in encoded_text if char in valid_chars])
    
    # Use the filtered text
    original_text = filtered_text
    cleaned_text = original_text
    
    # If there's no alphabet characters, return the original text
    if not cleaned_text:
        return ""
    
    # Matris oluştur
    matrix = [['' for _ in range(len(cleaned_text))] for _ in range(key)]
    
    # Zigzag desenine göre matrise şifrelenmiş metni yerleştir
    row, direction = 0, 1
    for i in range(len(cleaned_text)):
        matrix[row][i] = '*'
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction
    
    # Matristen çözülmüş metni oluştur
    index = 0
    for i in range(key):
        for j in range(len(cleaned_text)):
            if matrix[i][j] == '*' and index < len(cleaned_text):
                matrix[i][j] = cleaned_text[index]
                index += 1
    
    decoded_text = ''
    row, direction = 0, 1
    for i in range(len(cleaned_text)):
        decoded_text += matrix[row][i]
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction
    
    return decoded_text

def main():
    operation = input("Would you like to encrypt or decrypt? (encrypt/decrypt): ").lower()
    if operation == 'e':
        text = input("Enter the text to encrypt: ")
        key = int(input("Enter the number of rows in the zigzag pattern: "))
        encrypted_text = Zigzag_encode(text, key)
        print("Encrypted Text:", encrypted_text)
    elif operation == 'd':
        text = input("Enter the text to decrypt: ")
        key = int(input("Enter the number of rows in the zigzag pattern: "))
        decrypted_text = Zigzag_decode(text, key)
        print("Decrypted Text:", decrypted_text)
    else:
        print("Invalid operation! Please choose 'encrypt' or 'decrypt'.")

if __name__ == "__main__":
    main()
