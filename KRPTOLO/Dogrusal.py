def linear_cipher_encrypt(text, key1, key2):
    alphabet = 'abcçdefgğhıijklmnoöprsştuüvyz'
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
    filtered_text = ''
    for char in text_lower:
        if char in alphabet:
            filtered_text += char
    
    # If there's no valid character, return empty string
    if not filtered_text:
        return ""
    
    # Encrypt using the filtered text
    for char in filtered_text:
        try:
            index = (alphabet.index(char) * key1 + key2) % 29
            encrypted_text += alphabet[index]
        except ValueError:
            # Skip invalid characters
            continue

    return encrypted_text

def linear_cipher_decrypt(encrypted_text, key1, key2):
    alphabet = 'abcçdefgğhıijklmnoöprsştuüvyz'
    decrypted_text = ''
    
    # Remove spaces
    encrypted_text = encrypted_text.replace(" ", "")
    
    # Convert to lowercase
    encrypted_text = encrypted_text.lower()
    
    # Only keep valid Turkish characters
    filtered_text = ''
    for char in encrypted_text:
        if char in alphabet:
            filtered_text += char
    
    # If there's no valid character, return empty string
    if not filtered_text:
        return ""

    mod_inv = _modinv(key1, 29)

    # Decrypt using the filtered text
    for char in filtered_text:
        try:
            index = (mod_inv * (alphabet.index(char) - key2)) % 29
            decrypted_text += alphabet[index]
        except ValueError:
            # Skip invalid characters
            continue

    return decrypted_text

def _modinv(a, m):
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    return x1 + m0 if x1 < 0 else x1 