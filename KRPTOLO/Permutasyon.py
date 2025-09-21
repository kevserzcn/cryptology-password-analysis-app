def permute(text, key, permutation):
    # Boş giriş kontrolü
    if not text or len(text) == 0:
        return ""
    
    # Remove spaces
    text = text.replace(" ", "")
    
    # Convert to lowercase
    text = text.lower()
    
    # Türkçe alfabedeki geçerli karakterleri tanımla
    valid_chars = 'abcçdefgğhıijklmnoöprsştuüvyz'
    
    # Sadece geçerli karakterleri koru
    text = ''.join([char for char in text if char in valid_chars])
    
    # Save the original text to track non-alphabet characters
    original_text = text
    
    # Extract only alphabet characters for encryption
    cleaned_text = original_text
    
    # If there's no alphabet characters, return the original text
    if not cleaned_text:
        return original_text
    
    # Metni parçalara böler
    chunks = [cleaned_text[i:i+key] for i in range(0, len(cleaned_text), key)]
    
    # Eksik karakterleri 'a' ile doldurur
    if chunks and len(chunks[-1]) < key:
        chunks[-1] += 'a' * (key - len(chunks[-1]))
    
    # Şifrelenmiş metni tutmak için boş bir string oluşturur
    encrypted_text = ''

    # Her parça için permütasyon uygular
    for chunk in chunks:
        # Parçadaki karakterlerin sırasını değiştirmek için permütasyonu kullanır
        permuted_chunk = ''
        for i in range(len(permutation)):
            index = int(permutation[i]) - 1
            if index < len(chunk):
                permuted_chunk += chunk[index]
        # Şifrelenmiş metne ekler
        encrypted_text += permuted_chunk
    
    return encrypted_text

def inverse_permutation(permutation):
    """
    Bir permütasyonun tersini hesaplar
    Örneğin, "321" permütasyonunun tersi "321" olur (kendi kendisinin tersi)
    "4213" permütasyonunun tersi "2431" olur
    """
    # Permütasyon sırasını int listesine dönüştür
    perm_list = [int(char) for char in permutation]
    
    # Permütasyonun tersini hesapla
    inverse = ['0'] * len(perm_list)
    for i in range(len(perm_list)):
        position = perm_list[i] - 1  # Permütasyon 1'den başladığı için -1
        inverse[position] = str(i + 1)  # İndeks 0'dan başladığı için +1
    
    # Listeyi stringe çevir
    return ''.join(inverse)

def decrypt_permutation(text, key, permutation):
    """
    Permütasyon şifrelemesinin tersini yapar
    """
    # Şifreleme ile aynıdır, sadece permütasyonun tersi kullanılır
    inverse_perm = inverse_permutation(permutation)
    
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
    
    # Cleaned text for decryption
    cleaned_text = original_text
    
    # If there's no alphabet characters, return the original text
    if not cleaned_text:
        return original_text
    
    # Tersi permütasyon ile şifreyi çöz
    chunks = [cleaned_text[i:i+key] for i in range(0, len(cleaned_text), key)]
    
    decrypted_text = ''
    
    # Her parça için ters permütasyon uygular
    for chunk in chunks:
        # Parçadaki karakterlerin sırasını değiştirmek için ters permütasyonu kullanır
        decrypted_chunk = ''
        for i in range(len(inverse_perm)):
            index = int(inverse_perm[i]) - 1
            if index < len(chunk):
                decrypted_chunk += chunk[index]
        # Çözülmüş metne ekler
        decrypted_text += decrypted_chunk
    
    # Son parçadaki dolgu karakterlerini ('a') temizle
    while decrypted_text and decrypted_text.endswith('a'):
        decrypted_text = decrypted_text[:-1]
    
    return decrypted_text

def encrypt(text, key):
    """UI için uyum sağlayıcı fonksiyon"""
    # Varsayılan permütasyon - tersten sırala
    permutation = "".join([str(i) for i in range(key, 0, -1)])
    return permute(text, key, permutation)

def decrypt(text, key):
    """UI için uyum sağlayıcı fonksiyon"""
    # Varsayılan permütasyon - tersten sırala
    permutation = "".join([str(i) for i in range(key, 0, -1)])
    return decrypt_permutation(text, key, permutation)

def main():
    text = input("Enter the text to encrypt: ")
    key = int(input("Enter the key length: "))
    permutation = input("Enter the permutation (e.g., 32541): ")

    # Permütasyon anahtarının doğruluğunu kontrol eder
    if sorted(permutation) != sorted([str(i) for i in range(1, key + 1)]):
        print("Invalid permutation key!")
        return

    encrypted_text = permute(text, key, permutation)
    print("Encrypted Text:", encrypted_text)
    
    decrypted_text = decrypt_permutation(encrypted_text, key, permutation)
    print("Decrypted Text:", decrypted_text)

if __name__ == "__main__":
    main()
