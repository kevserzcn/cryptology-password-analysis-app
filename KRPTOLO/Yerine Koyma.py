def encrypt(text):
    turkish_alphabet = 'abcçdefgğhıijklmnoöprsştuüvyz'
    mixed_alphabet = 'zyvüutşsrpöonmlkjiıhğgfedçcba'
    encrypted_text = ''
    
    # Remove spaces
    text = text.replace(" ", "")
    
    # Convert to lowercase, handling special case for İ
    text_lower = ''
    for char in text:
        if char == 'İ':  # Özel durum: İ harfi
            text_lower += 'i'
        else:
            text_lower += char.lower()
    
    # Only keep valid Turkish characters
    text_filtered = ''
    for char in text_lower:
        if char in turkish_alphabet:
            text_filtered += char
    
    # Encrypt using the filtered text
    for char in text_filtered:
        index = turkish_alphabet.find(char)
        if index != -1:  # Char is in the alphabet
            encrypted_text += mixed_alphabet[index]
        else:
            encrypted_text += char

    return encrypted_text

def decrypt(encrypted_text):
    turkish_alphabet = 'abcçdefgğhıijklmnoöprsştuüvyz'
    mixed_alphabet = 'zyvüutşsrpöonmlkjiıhğgfedçcba'
    decrypted_text = ''
    
    # Remove spaces
    encrypted_text = encrypted_text.replace(" ", "")
    
    # Convert to lowercase
    encrypted_text = encrypted_text.lower()
    
    # Only keep valid characters from mixed alphabet
    filtered_text = ''
    for char in encrypted_text:
        if char in mixed_alphabet:
            filtered_text += char
    
    # Decrypt using the filtered text
    for char in filtered_text:
        index = mixed_alphabet.find(char)
        if index != -1:  # Char is in the alphabet
            decrypted_text += turkish_alphabet[index]
        else:
            decrypted_text += char

    return decrypted_text

def main():
    choice = input("Enter 'e' to encrypt a message, 'd' to decrypt: ")
    if choice == 'e':
        text = input("Enter the message to encrypt: ")
        text = text.replace(" ", "")
        print("Encrypted Text:", encrypt(text))
    elif choice == 'd':
        encrypted_text = input("Enter the encrypted message: ")
        encrypted_text = encrypted_text.replace(" ", "")
        print("Decrypted Text:", decrypt(encrypted_text))
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
