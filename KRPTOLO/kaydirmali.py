alfabe = 'abcçdefgğhıijklmnoöprsştuüvyz'

def sifrele(metin, k):
    # Boşlukları temizle
    metin = metin.replace(" ", "")
    
    # Metni küçük harfe çevir
    metin = metin.lower()
    
    # Sadece Türkçe alfabedeki karakterleri filtrele
    filtrelenmis_metin = ''
    for karakter in metin:
        if karakter == 'İ':
            filtrelenmis_metin += 'i'
        elif karakter in alfabe:
            filtrelenmis_metin += karakter
    
    # Şifreleme işlemini sadece geçerli karakterler üzerinde uygula
    sifreli_metin = ''
    for karakter in filtrelenmis_metin:
        indis = (alfabe.find(karakter) + k) % 29
        sifreli_metin += alfabe[indis]
    
    return sifreli_metin

def sifre_coz(sifreli_metin, k):
    return sifrele(sifreli_metin, -k)

def main():
    secim = input("Metni şifrelemek için 'e', şifreyi çözmek için 'd' girin: ")
    if secim == 'e':
        metin = input("Şifrelemek istediğiniz metni girin: ")
        metin = metin.replace(" ", "")
        k = int(input("Kaç harf kaydırma yapmak istediğinizi belirtin: "))
        print("Şifreli Metin:", sifrele(metin, k))
    elif secim == 'd':
        sifreli_metin = input("Çözmek istediğiniz şifreli metni girin: ")
        k = int(input("Kaç harf kaydırıldığını belirtin: "))
        print("Orijinal Metin:", sifre_coz(sifreli_metin, k))
    else:
        print("Geçersiz seçim!")

if __name__ == "__main__":
    main() 