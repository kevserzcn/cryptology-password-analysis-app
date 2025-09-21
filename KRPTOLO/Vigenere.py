TURKISH_ALPHABET = 'ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ'
ALPHABET_LEN = len(TURKISH_ALPHABET)

def vigenere_encrypt(text, key):
    if not key:
        return text  # Return original text if no key is provided
        
    text = text.replace(" ", "")
    text = text.lower()  # Convert all to lowercase first
    
    # Define valid Turkish alphabet characters in lowercase
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    # Filter out invalid characters
    text = ''.join([char for char in text if char.lower() in valid_chars])
    
    result = ""
    key = key.upper()
    key_idx = 0
    
    for char in text:
        char_upper = char.upper()
        # Only process valid Turkish characters
        if char_upper in TURKISH_ALPHABET:
            t_idx = TURKISH_ALPHABET.index(char_upper)
            k_idx = TURKISH_ALPHABET.index(key[key_idx % len(key)])
            encrypted_char = TURKISH_ALPHABET[(t_idx + k_idx) % ALPHABET_LEN]
            
            # Always use lowercase
            result += encrypted_char.lower()
                
            key_idx += 1
    
    return result

def vigenere_decrypt(ciphertext, key):
    if not key:
        return ciphertext  # Return original text if no key is provided
        
    ciphertext = ciphertext.replace(" ", "")
    ciphertext = ciphertext.lower()  # Convert all to lowercase first
    
    # Define valid Turkish alphabet characters in lowercase
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    # Filter out invalid characters
    ciphertext = ''.join([char for char in ciphertext if char.lower() in valid_chars])
    
    result = ""
    key = key.upper()
    key_idx = 0
    
    for char in ciphertext:
        char_upper = char.upper()
        # Only process valid Turkish characters
        if char_upper in TURKISH_ALPHABET:
            c_idx = TURKISH_ALPHABET.index(char_upper)
            k_idx = TURKISH_ALPHABET.index(key[key_idx % len(key)])
            decrypted_char = TURKISH_ALPHABET[(c_idx - k_idx) % ALPHABET_LEN]
            
            # Always use lowercase
            result += decrypted_char.lower()
                
            key_idx += 1
    
    return result

encrypt = vigenere_encrypt
decrypt = vigenere_decrypt

def main():
    text = input("Enter the text to encrypt: ")
    key = input("Enter the key: ")
    encrypted_text = encrypt(text, key)
    print("Encrypted Text:", encrypted_text)

if __name__ == "__main__":
    main()
