import tkinter as tk
from tkinter import ttk, messagebox, font, filedialog
import os
import importlib.util
import sys
import datetime
import numpy as np

class KriptolojiUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Kriptoloji Algoritmaları")
        self.root.geometry("900x700")
        
        # Tema ve renkler
        self.bg_color = "#F0F5FA"
        self.fg_color = "#333333"
        self.accent_color = "#7AA0D3"
        self.secondary_color = "#C0D0E5"
        
        # İşlem geçmişi
        self.islem_gecmisi = []
        
        # Ana pencere arka planını ayarla
        self.root.configure(bg=self.bg_color)
        
        # ttk stilleri
        self.style = ttk.Style()
        self.style.configure("TFrame", background=self.bg_color)
        self.style.configure("TLabelframe", background=self.bg_color, foreground=self.fg_color)
        self.style.configure("TLabelframe.Label", background=self.bg_color, foreground=self.fg_color, font=('Helvetica', 10, 'bold'))
        self.style.configure("TLabel", background=self.bg_color, foreground=self.fg_color)
        self.style.configure("TButton", background=self.accent_color, foreground=self.fg_color, font=('Helvetica', 10))
        self.style.configure("TRadiobutton", background=self.bg_color, foreground=self.fg_color)
        
        # Ana frame için arka planı ayarla
        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill="both", expand=True)
        
        # Başlık
        self.baslik_frame = ttk.Frame(self.main_frame)
        self.baslik_frame.pack(fill="x", padx=15, pady=10)
        
        self.baslik_label = ttk.Label(self.baslik_frame, text="KRİPTOLOJİ ALGORİTMALARI", 
                                    font=('Helvetica', 18, 'bold'))
        self.baslik_label.pack(pady=10)
        
        # Ana içerik için bir alt frame
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(fill="both", expand=True, padx=15, pady=5)
        
        # Sol ve sağ panel için container
        self.panel_frame = ttk.Frame(self.content_frame)
        self.panel_frame.pack(fill="both", expand=True)
        
        # Sol panel - algoritma seçimi
        self.left_panel = ttk.Frame(self.panel_frame)
        self.left_panel.pack(side="left", fill="y", padx=(0, 5), pady=5, expand=False)
        
        # Algoritma listesi
        self.algoritma_adlari = self.algoritmalari_bul()
        
        # Algoritma seçim başlığı
        self.alg_baslik = ttk.Label(self.left_panel, text="Algoritma Seçimi", 
                                 font=('Helvetica', 12, 'bold'))
        self.alg_baslik.pack(fill="x", pady=5)
        
        # Algoritma listesi için bir frame
        self.alg_list_frame = ttk.Frame(self.left_panel)
        self.alg_list_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Algoritma listesi
        self.algoritma_var = tk.StringVar()
        if self.algoritma_adlari:
            self.algoritma_var.set(self.algoritma_adlari[0])
            
        for alg in self.algoritma_adlari:
            rb = ttk.Radiobutton(self.alg_list_frame, text=alg, variable=self.algoritma_var, 
                              value=alg, command=self.algoritma_degistir)
            rb.pack(anchor="w", padx=5, pady=2, fill="x")
        
        # Sağ panel - ana içerik
        self.right_panel = ttk.Frame(self.panel_frame)
        self.right_panel.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        
        # Metin girişi
        self.metin_frame = ttk.LabelFrame(self.right_panel, text="Metin")
        self.metin_frame.pack(fill="both", expand=True, pady=5)
        
        self.metin_giris = tk.Text(self.metin_frame, height=5, font=('Helvetica', 10), bg="#F0F0F0", fg="#333333")
        self.metin_giris.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Metin için kaydırma çubuğu
        self.metin_scroll = ttk.Scrollbar(self.metin_giris, command=self.metin_giris.yview)
        self.metin_giris.configure(yscrollcommand=self.metin_scroll.set)
        self.metin_scroll.pack(side="right", fill="y")
        
        # Anahtar girişi
        self.anahtar_frame = ttk.LabelFrame(self.right_panel, text="Anahtar")
        self.anahtar_frame.pack(fill="x", pady=5)
        
        # Dinamik olarak güncellenen anahtar alanları
        self.anahtar_alanlari = []
        
        # Başlangıç anahtar alanı için bir iç frame
        self.anahtar_inner_frame = ttk.Frame(self.anahtar_frame)
        self.anahtar_inner_frame.pack(fill="x", padx=10, pady=10)
        
        # Başlangıç anahtar alanı
        self.anahtar_label = ttk.Label(self.anahtar_inner_frame, text="Anahtar:", font=('Helvetica', 10))
        self.anahtar_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.anahtar_entry = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
        self.anahtar_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        self.anahtar_alanlari.append((self.anahtar_label, self.anahtar_entry))
        
        self.anahtar_inner_frame.columnconfigure(1, weight=1)
        
        # İşlem butonları için alt frame
        self.islem_frame = ttk.Frame(self.right_panel)
        self.islem_frame.pack(fill="x", pady=10)
        
        # Bilgi ve açıklama butonu
        self.aciklama_btn = ttk.Button(self.islem_frame, text="Algoritma Bilgisi", 
                                     command=self.goster_secili_algoritma_aciklamasi)
        self.aciklama_btn.pack(side="left", padx=5)
        
        # İşlem butonları
        self.sifrele_btn = ttk.Button(self.islem_frame, text="Şifrele", command=self.sifrele)
        self.sifrele_btn.pack(side="left", padx=5)
        
        self.coz_btn = ttk.Button(self.islem_frame, text="Şifreyi Çöz", command=self.sifre_coz)
        self.coz_btn.pack(side="left", padx=5)
        
        self.karsilastir_btn = ttk.Button(self.islem_frame, text="Karşılaştır", command=self.goster_karsilastirma)
        self.karsilastir_btn.pack(side="left", padx=5)
        
        self.temizle_btn = ttk.Button(self.islem_frame, text="Temizle", command=self.temizle)
        self.temizle_btn.pack(side="left", padx=5)
        
        self.cikis_btn = ttk.Button(self.islem_frame, text="Çıkış", command=self.cikis)
        self.cikis_btn.pack(side="right", padx=5)
        
        # Sonuç alanı
        self.sonuc_frame = ttk.LabelFrame(self.right_panel, text="Sonuç")
        self.sonuc_frame.pack(fill="both", expand=True, pady=5)
        
        self.sonuc_text = tk.Text(self.sonuc_frame, height=5, font=('Helvetica', 10), bg="#F0F0F0", fg="#333333")
        self.sonuc_text.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Sonuç için kaydırma çubuğu
        self.sonuc_scroll = ttk.Scrollbar(self.sonuc_text, command=self.sonuc_text.yview)
        self.sonuc_text.configure(yscrollcommand=self.sonuc_scroll.set)
        self.sonuc_scroll.pack(side="right", fill="y")
        
        # Durum çubuğu
        self.durum_cubugu = ttk.Label(root, text="Hazır", relief="sunken", anchor="w")
        self.durum_cubugu.pack(side="bottom", fill="x")
        
        # Algoritma açıklamaları
        self.algoritma_aciklamalari = {
            "Sezar": "Sezar şifrelemesi, metindeki her harfi alfabede belirli bir sayı kadar ileriye kaydırarak şifreleyen basit bir şifreleme yöntemidir. Kaydırma değeri sabittir ve şifreleme anahtarı olarak kullanılır.",
            "kaydirmali": "Kaydırmalı şifreleme, Sezar şifrelemesine benzer şekilde çalışır, ancak kullanıcı tarafından belirlenen kaydırma miktarıyla harflerin yerini değiştirir.",
            "Doğrusal": "Doğrusal şifreleme, her harfin indeks değerine doğrusal bir dönüşüm (ax + b) uygulayarak yeni bir harf elde etme yöntemidir. İki anahtar (a ve b) kullanılır.",
            "Permütasyon": "Permütasyon şifrelemesi, metni belirli uzunluktaki parçalara böler ve her parçanın içindeki karakterlerin sırasını belirli bir düzene göre değiştirir.",
            "Yer Değiştirme": "Yer Değiştirme şifrelemesi, metni bir tabloya satır satır yazıp, sütun sütun okuyarak karakterlerin sırasını değiştirir.",
            "Rota": "Rota şifrelemesi, metni bir matrise yerleştirip, spiral şeklinde okuyarak şifreleme yapar.",
            "RotaTwo": "RotaTwo, Rota algoritmasının farklı bir versiyonudur, yine spiral hareket kullanır ancak farklı bir okuma düzenine sahiptir.",
            "KareMatris": "Kare Matris şifrelemesi, metni 5x5 bir matrise yerleştirip, belirli kurallara göre karakterleri değiştirerek şifrelemek için kullanılır.",
            "Zigzag": "Zigzag şifrelemesi, metni zigzag (Z) şeklinde dağıtıp, sonra satır satır okuyarak şifreleme yapar.",
            "Vigenere": "Vigenere şifrelemesi, bir anahtar kelime kullanarak, metnin her harfini anahtarın karşılık gelen harfine göre kaydırarak şifreleyen polialfabetik bir şifreleme yöntemidir.",
            "Yerine Koyma": "Yerine Koyma şifrelemesi, alfabedeki her harfi başka bir harfle değiştirerek yapılan basit bir şifreleme yöntemidir. Bu implementasyonda Türk alfabesinin tersten yerleştirilmiş hali kullanılmıştır.",
            "Hill": "Hill şifrelemesi, matris tabanlı bir şifreleme yöntemidir. Metni matrise dönüştürüp, anahtar matrisinin tersi ile çarparak şifreleme yapar. Şifre çözme için anahtar matrisinin tersi kullanılır."
        }
        
        # İlk algoritma için arayüzü güncelle
        if self.algoritma_adlari:
            self.algoritma_degistir()
    
    def algoritmalari_bul(self):
        """Mevcut Python dosyalarını algoritma olarak tanımlar"""
        algoritma_adlari = []
        dosya_adi_eslestirme = {
            "YerDegistirme.py": "Yer Değiştirme",
            "Permutasyon.py": "Permütasyon"
        }
        
        for dosya in os.listdir("."):
            if dosya.endswith(".py") and dosya != "kriptoloji_ui.py" and not dosya.startswith("__"):
                if dosya in dosya_adi_eslestirme:
                    algoritma_adlari.append(dosya_adi_eslestirme[dosya])
                else:
                    algoritma_adi = os.path.splitext(dosya)[0]
                    algoritma_adlari.append(algoritma_adi)
        
        return sorted(algoritma_adlari)  # Algoritmaları alfabetik sıralar
    
    def algoritma_degistir(self):
        """Seçilen algoritmaya göre anahtar alanlarını günceller"""
        # Önceki anahtar alanlarını temizle
        for label, entry in self.anahtar_alanlari:
            label.destroy()
            entry.destroy()
        
        self.anahtar_alanlari = []
        
        # İç frame'i temizle ve yeniden oluştur
        self.anahtar_inner_frame.destroy()
        self.anahtar_inner_frame = ttk.Frame(self.anahtar_frame)
        self.anahtar_inner_frame.pack(fill="x", padx=10, pady=10)
        self.anahtar_inner_frame.columnconfigure(1, weight=1)
        
        # Seçilen algoritma
        secilen_algoritma = self.algoritma_var.get()
        print(f"Seçilen algoritma: {secilen_algoritma}")
        
        # Durum çubuğunu güncelle
        self.durum_cubugu.config(text=f"Aktif Algoritma: {secilen_algoritma}")
        
        # Algoritmanın tipine göre alanları oluştur
        if secilen_algoritma == "kaydirmali":
            # Tek anahtar (sayı)
            self.anahtar_label = ttk.Label(self.anahtar_inner_frame, text="Kaydırma Değeri:", font=('Helvetica', 10))
            self.anahtar_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label, self.anahtar_entry))
        
        elif secilen_algoritma == "Doğrusal" or secilen_algoritma == "Dogrusal":
            print("Doğrusal algoritması seçildi, iki alan oluşturuluyor")
            # İki anahtar (a ve b değerleri)
            self.anahtar_label1 = ttk.Label(self.anahtar_inner_frame, text="a Değeri:", font=('Helvetica', 10))
            self.anahtar_label1.grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry1 = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry1.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label1, self.anahtar_entry1))
            
            self.anahtar_label2 = ttk.Label(self.anahtar_inner_frame, text="b Değeri:", font=('Helvetica', 10))
            self.anahtar_label2.grid(row=1, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry2 = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry2.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label2, self.anahtar_entry2))
            
            # Açıklama etiketi ekle
            self.aciklama_label = ttk.Label(self.anahtar_inner_frame, 
                                          text="Not: a değeri 29 ile aralarında asal olmalıdır.", 
                                          font=('Helvetica', 9, 'italic'))
            self.aciklama_label.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="w")
        
        elif secilen_algoritma == "Permütasyon":
            # Permütasyon için iki alan: anahtar uzunluğu ve permütasyon
            self.anahtar_label1 = ttk.Label(self.anahtar_inner_frame, text="Anahtar Uzunluğu:", font=('Helvetica', 10))
            self.anahtar_label1.grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry1 = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry1.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label1, self.anahtar_entry1))
            
            self.anahtar_label2 = ttk.Label(self.anahtar_inner_frame, text="Permütasyon Sırası:", font=('Helvetica', 10))
            self.anahtar_label2.grid(row=1, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry2 = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry2.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label2, self.anahtar_entry2))
            
            # Açıklama etiketi ekle
            self.aciklama_label = ttk.Label(self.anahtar_inner_frame, 
                                         text="Not: Permütasyon örneği - 3 karakterlik bir anahtar için '321'", 
                                         font=('Helvetica', 9, 'italic'))
            self.aciklama_label.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="w")
        
        elif secilen_algoritma == "Yer Değiştirme" or secilen_algoritma == "Rota" or secilen_algoritma == "RotaTwo" or secilen_algoritma == "Zigzag":
            # Sayısal anahtar
            self.anahtar_label = ttk.Label(self.anahtar_inner_frame, text="Anahtar (Sayı):", font=('Helvetica', 10))
            self.anahtar_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label, self.anahtar_entry))
        
        elif secilen_algoritma == "Vigenere":
            # Metin anahtarı
            self.anahtar_label = ttk.Label(self.anahtar_inner_frame, text="Anahtar Kelime:", font=('Helvetica', 10))
            self.anahtar_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label, self.anahtar_entry))
        
        elif secilen_algoritma == "Hill":
            # Matris boyutu ve değerleri için alanlar
            self.anahtar_label1 = ttk.Label(self.anahtar_inner_frame, text="Matris Boyutu (n):", font=('Helvetica', 10))
            self.anahtar_label1.grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry1 = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry1.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label1, self.anahtar_entry1))
            
            self.anahtar_label2 = ttk.Label(self.anahtar_inner_frame, text="Matris Değerleri (virgülle ayırın):", font=('Helvetica', 10))
            self.anahtar_label2.grid(row=1, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry2 = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry2.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label2, self.anahtar_entry2))
        
        elif secilen_algoritma == "KareMatris":
            pass
        
        else:
            # Genel anahtar
            self.anahtar_label = ttk.Label(self.anahtar_inner_frame, text="Anahtar:", font=('Helvetica', 10))
            self.anahtar_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.anahtar_entry = ttk.Entry(self.anahtar_inner_frame, font=('Helvetica', 10))
            self.anahtar_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
            self.anahtar_alanlari.append((self.anahtar_label, self.anahtar_entry))
    
    def yuk_modul(self, modul_adi):
        """Python modülünü dinamik olarak yükler"""
        # Algoritma adı ile dosya adı eşleştirmesi
        dosya_adi_eslestirme = {
            "Yer Değiştirme": "YerDegistirme",
            "Doğrusal": "Dogrusal",
            "Permütasyon": "Permutasyon",
            "kaydirmali": "kaydirmali"
        }
        
        dosya_adi = dosya_adi_eslestirme.get(modul_adi, modul_adi)
        dosya_yolu = f"{dosya_adi}.py"
        modul_adi = os.path.splitext(os.path.basename(dosya_yolu))[0]
        
        print(f"Yüklenmek istenen modül: {modul_adi}, Dosya yolu: {dosya_yolu}")
        
        try:
            # Önce dosya var mı kontrol edelim
            if not os.path.exists(dosya_yolu):
                print(f"HATA: Dosya bulunamadı: {dosya_yolu}")
                raise FileNotFoundError(f"Dosya bulunamadı: {dosya_yolu}")
                
            spec = importlib.util.spec_from_file_location(modul_adi, dosya_yolu)
            modul = importlib.util.module_from_spec(spec)
            sys.modules[modul_adi] = modul
            spec.loader.exec_module(modul)
            print(f"Modül başarıyla yüklendi: {modul_adi}")
            
            # Yüklenen modüldeki fonksiyonları kontrol edelim
            if modul_adi == "Permutasyon":
                print(f"Permutasyon modülü içeriği: {dir(modul)}")
                
            return modul
        except Exception as e:
            print(f"Modül yükleme hatası: {str(e)}")
            raise e
    
    def sifrele(self):
        """Metni seçilen algoritmaya göre şifreler"""
        try:
            secilen_algoritma = self.algoritma_var.get()
            metin = self.metin_giris.get("1.0", "end-1c")
            
            if not metin:
                messagebox.showerror("Hata", "Lütfen şifrelenecek metni girin.")
                return
            
            # Durum çubuğunu güncelle
            self.durum_cubugu.config(text=f"Şifreleniyor: {secilen_algoritma}")
            
            # Modülü yükle
            modul = self.yuk_modul(secilen_algoritma)
            
            # Algoritma türüne göre işlemi gerçekleştir
            sifreli_metin = ""
            
            # Her algoritma için doğru fonksiyonu çağır
            if secilen_algoritma == "kaydirmali":
                anahtar = int(self.anahtar_entry.get())
                sifreli_metin = modul.sifrele(metin, anahtar)
            
            elif secilen_algoritma == "Doğrusal" or secilen_algoritma == "Dogrusal":
                key1 = int(self.anahtar_entry1.get())
                key2 = int(self.anahtar_entry2.get())
                sifreli_metin = modul.linear_cipher_encrypt(metin, key1, key2)
            
            elif secilen_algoritma == "Permütasyon":
                print("Permutasyon şifreleme çağrılıyor...")
                try:
                    # İki parametre ile çalışan versiyonu 
                    if hasattr(self, 'anahtar_entry1') and hasattr(self, 'anahtar_entry2'):
                        key = int(self.anahtar_entry1.get())
                        permutation = self.anahtar_entry2.get()
                        print(f"İki parametre ile çağrılıyor - key: {key}, permutation: {permutation}")
                        
                        # Permütasyon kontrolü
                        if sorted(permutation) != sorted([str(i) for i in range(1, key + 1)]):
                            messagebox.showerror("Hata", f"Geçersiz permütasyon anahtarı! {key} uzunluğu için 1'den {key}'e kadar olan sayılar kullanılmalıdır.")
                            return
                        
                        print(f"permute fonksiyonu çağrılıyor - modul: {modul.__name__}, metin: {metin}, key: {key}, permutation: {permutation}")
                        if hasattr(modul, 'permute'):
                            sifreli_metin = modul.permute(metin, key, permutation)
                        else:
                            print(f"HATA: permute fonksiyonu bulunamadı. Mevcut fonksiyonlar: {dir(modul)}")
                            messagebox.showerror("Hata", "Permütasyon modülünde 'permute' fonksiyonu bulunamadı.")
                            return
                    else:
                        # Tek parametre ile çalışan alternatif versiyon
                        key = int(self.anahtar_entry.get())
                        print(f"Tek parametre ile çağrılıyor - key: {key}")
                        
                        if hasattr(modul, 'encrypt'):
                            sifreli_metin = modul.encrypt(metin, key)
                        else:
                            print(f"HATA: encrypt fonksiyonu bulunamadı. Mevcut fonksiyonlar: {dir(modul)}")
                            messagebox.showerror("Hata", "Permütasyon modülünde 'encrypt' fonksiyonu bulunamadı.")
                            return
                    
                    print(f"Şifrelenmiş metin: {sifreli_metin}")
                except Exception as e:
                    messagebox.showerror("Hata", f"Permütasyon şifreleme hatası: {str(e)}")
                    print(f"Permütasyon hatası: {str(e)}")
                    import traceback
                    traceback.print_exc()
                    return
            
            elif secilen_algoritma == "Yer Değiştirme":
                try:
                    key = int(self.anahtar_entry.get())
                    sifreli_metin = modul.encrypt(metin, key)
                except Exception as e:
                    messagebox.showerror("Hata", f"Şifreleme hatası: {str(e)}")
                    return
            
            elif secilen_algoritma == "Zigzag":
                key = int(self.anahtar_entry.get())
                sifreli_metin = modul.Zigzag_encode(metin, key)
            
            elif secilen_algoritma == "Vigenere":
                key = self.anahtar_entry.get()
                sifreli_metin = modul.encrypt(metin, key)
            
            elif secilen_algoritma == "Yerine Koyma":
                sifreli_metin = modul.encrypt(metin)
            
            elif secilen_algoritma == "Rota":
                key = int(self.anahtar_entry.get())
                sifreli_metin = modul.encrypt(metin, key)
                
            elif secilen_algoritma == "RotaTwo":
                key = int(self.anahtar_entry.get())
                modul.decode_and_print(metin, key)
                sifreli_metin = "Matris görüntüleme işlevi ayrı bir pencerede açılmalıdır."
            elif secilen_algoritma == "Hill":
                n = int(self.anahtar_entry1.get())
                matris_str = self.anahtar_entry2.get()
                matris_list = [int(x.strip()) for x in matris_str.split(",")]
                key_matrix = np.array(matris_list).reshape(n, n)
                sifreli_metin = modul.hill_encrypt(metin, key_matrix)
            elif secilen_algoritma == "KareMatris":
                sifreli_metin = modul.encrypt(metin)
            else:
                messagebox.showinfo("Bilgi", 
                    f"{secilen_algoritma} algoritması doğrudan entegre edilemedi. "
                    "Lütfen orijinal dosyayı çalıştırın.")
                return
            
            # Sonucu göster
            self.sonuc_text.delete("1.0", "end")
            self.sonuc_text.insert("1.0", sifreli_metin)
            
            # İşlemi geçmişe kaydet
            self.kaydet_gecmis("Şifreleme", secilen_algoritma, metin, sifreli_metin)
            
            # Durum çubuğunu güncelle
            self.durum_cubugu.config(text=f"Şifreleme tamamlandı: {secilen_algoritma}")
            
        except Exception as e:
            messagebox.showerror("Hata", f"Şifreleme işlemi başarısız: {str(e)}")
            import traceback
            traceback.print_exc()
            self.durum_cubugu.config(text=f"Hata: {str(e)}")
    
    def sifre_coz(self):
        """Şifrelenmiş metni çözer"""
        try:
            secilen_algoritma = self.algoritma_var.get()
            sifreli_metin = self.metin_giris.get("1.0", "end-1c")
            
            if not sifreli_metin:
                messagebox.showerror("Hata", "Lütfen çözülecek şifrelenmiş metni girin.")
                return
            
            # Durum çubuğunu güncelle
            self.durum_cubugu.config(text=f"Şifre çözülüyor: {secilen_algoritma}")
            
            # Modülü yükle
            modul = self.yuk_modul(secilen_algoritma)
            
            # Algoritma türüne göre işlemi gerçekleştir
            cozulmus_metin = ""
            
            # Her algoritma için doğru fonksiyonu çağır
            if secilen_algoritma == "kaydirmali":
                anahtar = int(self.anahtar_entry.get())
                cozulmus_metin = modul.sifre_coz(sifreli_metin, anahtar)
            
            elif secilen_algoritma == "Doğrusal" or secilen_algoritma == "Dogrusal":
                key1 = int(self.anahtar_entry1.get())
                key2 = int(self.anahtar_entry2.get())
                cozulmus_metin = modul.linear_cipher_decrypt(sifreli_metin, key1, key2)
            
            elif secilen_algoritma == "Permütasyon":
                print("Permutasyon şifre çözme çağrılıyor...")
                try:
                    # İki parametre ile çalışan versiyonu 
                    if hasattr(self, 'anahtar_entry1') and hasattr(self, 'anahtar_entry2'):
                        key = int(self.anahtar_entry1.get())
                        permutation = self.anahtar_entry2.get()
                        print(f"İki parametre ile çağrılıyor - key: {key}, permutation: {permutation}")
                        
                        # Permütasyon kontrolü
                        if sorted(permutation) != sorted([str(i) for i in range(1, key + 1)]):
                            messagebox.showerror("Hata", f"Geçersiz permütasyon anahtarı! {key} uzunluğu için 1'den {key}'e kadar olan sayılar kullanılmalıdır.")
                            return
                        
                        print(f"decrypt_permutation fonksiyonu çağrılıyor - modul: {modul.__name__}, metin: {sifreli_metin}, key: {key}, permutation: {permutation}")
                        if hasattr(modul, 'decrypt_permutation'):
                            cozulmus_metin = modul.decrypt_permutation(sifreli_metin, key, permutation)
                        else:
                            print(f"HATA: decrypt_permutation fonksiyonu bulunamadı. Mevcut fonksiyonlar: {dir(modul)}")
                            messagebox.showerror("Hata", "Permütasyon modülünde 'decrypt_permutation' fonksiyonu bulunamadı.")
                            return
                    else:
                        # Tek parametre ile çalışan alternatif versiyon
                        key = int(self.anahtar_entry.get())
                        print(f"Tek parametre ile çağrılıyor - key: {key}")
                        
                        if hasattr(modul, 'decrypt'):
                            cozulmus_metin = modul.decrypt(sifreli_metin, key)
                        else:
                            print(f"HATA: decrypt fonksiyonu bulunamadı. Mevcut fonksiyonlar: {dir(modul)}")
                            messagebox.showerror("Hata", "Permütasyon modülünde 'decrypt' fonksiyonu bulunamadı.")
                            return
                    
                    print(f"Çözülmüş metin: {cozulmus_metin}")
                except Exception as e:
                    messagebox.showerror("Hata", f"Permütasyon şifre çözme hatası: {str(e)}")
                    print(f"Permütasyon hatası: {str(e)}")
                    import traceback
                    traceback.print_exc()
                    return
            
            elif secilen_algoritma == "Yer Değiştirme":
                try:
                    key = int(self.anahtar_entry.get())
                    cozulmus_metin = modul.decrypt(sifreli_metin, key)
                except Exception as e:
                    messagebox.showerror("Hata", f"Şifre çözme hatası: {str(e)}")
                    return
            
            elif secilen_algoritma == "Zigzag":
                key = int(self.anahtar_entry.get())
                cozulmus_metin = modul.Zigzag_decode(sifreli_metin, key)
            
            elif secilen_algoritma == "Yerine Koyma":
                cozulmus_metin = modul.decrypt(sifreli_metin)
            
            elif secilen_algoritma == "Hill":
                n = int(self.anahtar_entry1.get())
                matris_str = self.anahtar_entry2.get()
                matris_list = [int(x.strip()) for x in matris_str.split(",")]
                key_matrix = np.array(matris_list).reshape(n, n)
                cozulmus_metin = modul.hill_decrypt(sifreli_metin, key_matrix)
            
            elif secilen_algoritma == "Vigenere":
                key = self.anahtar_entry.get()
                cozulmus_metin = modul.decrypt(sifreli_metin, key)
            
            elif secilen_algoritma == "KareMatris":
                cozulmus_metin = modul.decrypt(sifreli_metin)
            
            elif secilen_algoritma == "Rota":
                key = int(self.anahtar_entry.get())
                cozulmus_metin = modul.decrypt(sifreli_metin, key)
            
            else:
                messagebox.showinfo("Bilgi", 
                    f"{secilen_algoritma} için şifre çözme özelliği henüz entegre edilmedi. "
                    "Lütfen orijinal dosyayı çalıştırın.")
                return
            
            # Sonucu göster
            self.sonuc_text.delete("1.0", "end")
            self.sonuc_text.insert("1.0", cozulmus_metin)
            
            # İşlemi geçmişe kaydet
            self.kaydet_gecmis("Şifre Çözme", secilen_algoritma, sifreli_metin, cozulmus_metin)
            
            # Durum çubuğunu güncelle
            self.durum_cubugu.config(text=f"Şifre çözme tamamlandı: {secilen_algoritma}")
            
        except Exception as e:
            messagebox.showerror("Hata", f"Şifre çözme işlemi başarısız: {str(e)}")
            import traceback
            traceback.print_exc()
            self.durum_cubugu.config(text=f"Hata: {str(e)}")
    
    def temizle(self):
        """Metin ve sonuç alanlarını temizler"""
        self.metin_giris.delete("1.0", "end")
        self.sonuc_text.delete("1.0", "end")
        for _, entry in self.anahtar_alanlari:
            entry.delete(0, "end")
        self.durum_cubugu.config(text="Alanlar temizlendi")
    
    def cikis(self):
        """Uygulamadan çıkar"""
        if messagebox.askokcancel("Çıkış", "Uygulamadan çıkmak istediğinize emin misiniz?"):
            self.root.destroy()
    
    def goster_genel_bilgi(self):
        """Genel bilgi penceresini gösterir"""
        bilgi_pencere = tk.Toplevel(self.root)
        bilgi_pencere.title("Genel Bilgi")
        bilgi_pencere.geometry("600x400")
        bilgi_pencere.configure(bg=self.bg_color)
        
        bilgi_frame = ttk.Frame(bilgi_pencere, padding=15)
        bilgi_frame.pack(fill="both", expand=True)
        
        bilgi_baslik = ttk.Label(bilgi_frame, text="KRİPTOLOJİ UYGULAMASI", 
                                font=('Helvetica', 14, 'bold'))
        bilgi_baslik.pack(pady=(0, 10))
        
        bilgi_text = tk.Text(bilgi_frame, wrap="word", font=('Helvetica', 11), height=15, bg="#F0F0F0")
        bilgi_text.pack(fill="both", expand=True)
        
        # Bilgi metni için kaydırma çubuğu
        bilgi_scroll = ttk.Scrollbar(bilgi_text, command=bilgi_text.yview)
        bilgi_text.configure(yscrollcommand=bilgi_scroll.set)
        bilgi_scroll.pack(side="right", fill="y")
        
        bilgi_mesaji = """KRİPTOLOJİ UYGULAMASI GENEL BİLGİ

Bu uygulama, klasik kriptoloji algoritmalarını kullanarak metin şifreleme ve şifre çözme işlemlerini yapmanıza olanak sağlar.

Nasıl Kullanılır:
1. Sol menüden şifrelemek veya çözmek istediğiniz algoritmayı seçin
2. Şifrelemek veya çözmek istediğiniz metni giriş alanına yazın
3. Algoritmanın gerektirdiği anahtarları girin
4. 'Şifrele' veya 'Şifreyi Çöz' butonuna tıklayın
5. Sonuç, alt kısımdaki metin alanında görüntülenecektir

Türkçe Karakter Desteği:
Uygulamadaki algoritmaların çoğu Türkçe alfabeyi desteklemektedir.

Algoritma Açıklamaları:
Her algoritma hakkında daha fazla bilgi için "Yardım > Algoritma Açıklamaları" menüsünü kullanabilir veya "Algoritma Bilgisi" butonuna tıklayabilirsiniz.
"""
        
        bilgi_text.insert("1.0", bilgi_mesaji)
        bilgi_text.config(state="disabled")
        
        kapat_btn = ttk.Button(bilgi_frame, text="Kapat", command=bilgi_pencere.destroy)
        kapat_btn.pack(pady=10)
    
    def goster_algoritma_aciklamalari(self):
        """Tüm algoritma açıklamalarını gösterir"""
        aciklama_pencere = tk.Toplevel(self.root)
        aciklama_pencere.title("Algoritma Açıklamaları")
        aciklama_pencere.geometry("650x550")
        aciklama_pencere.configure(bg=self.bg_color)
        
        aciklama_frame = ttk.Frame(aciklama_pencere, padding=15)
        aciklama_frame.pack(fill="both", expand=True)
        
        aciklama_baslik = ttk.Label(aciklama_frame, text="KRİPTOLOJİ ALGORİTMALARI", 
                                   font=('Helvetica', 14, 'bold'))
        aciklama_baslik.pack(pady=(0, 10))
        
        aciklama_text = tk.Text(aciklama_frame, wrap="word", font=('Helvetica', 11), height=20, bg="#F0F0F0")
        aciklama_text.pack(fill="both", expand=True)
        
        # Açıklama için kaydırma çubuğu
        aciklama_scroll = ttk.Scrollbar(aciklama_text, command=aciklama_text.yview)
        aciklama_text.configure(yscrollcommand=aciklama_scroll.set)
        aciklama_scroll.pack(side="right", fill="y")
        
        # Tüm algoritma açıklamalarını ekle
        for algoritma, aciklama in self.algoritma_aciklamalari.items():
            aciklama_text.insert("end", f"{algoritma}:\n{aciklama}\n\n")
        
        aciklama_text.config(state="disabled")
        
        kapat_btn = ttk.Button(aciklama_frame, text="Kapat", command=aciklama_pencere.destroy)
        kapat_btn.pack(pady=10)
    
    def goster_secili_algoritma_aciklamasi(self):
        """Seçili algoritmanın açıklamasını gösterir"""
        secilen_algoritma = self.algoritma_var.get()
        
        if secilen_algoritma in self.algoritma_aciklamalari:
            aciklama = self.algoritma_aciklamalari[secilen_algoritma]
            
            # Özel açıklama penceresi
            aciklama_pencere = tk.Toplevel(self.root)
            aciklama_pencere.title(f"{secilen_algoritma} Algoritması")
            aciklama_pencere.geometry("500x300")
            aciklama_pencere.configure(bg=self.bg_color)
            
            aciklama_frame = ttk.Frame(aciklama_pencere, padding=15)
            aciklama_frame.pack(fill="both", expand=True)
            
            baslik = ttk.Label(aciklama_frame, text=f"{secilen_algoritma} Algoritması", 
                             font=('Helvetica', 12, 'bold'))
            baslik.pack(pady=(0, 10))
            
            aciklama_text = tk.Text(aciklama_frame, wrap="word", font=('Helvetica', 10), 
                                  height=10, width=50, bg="#F0F0F0")
            aciklama_text.pack(fill="both", expand=True)
            aciklama_text.insert("1.0", aciklama)
            aciklama_text.config(state="disabled")
            
            kapat_btn = ttk.Button(aciklama_frame, text="Kapat", command=aciklama_pencere.destroy)
            kapat_btn.pack(pady=10)
        else:
            messagebox.showinfo("Bilgi", f"{secilen_algoritma} algoritması için açıklama bulunmuyor.")
    
    def kaydet_gecmis(self, islem_turu, algoritma, metin, sonuc):
        """İşlemi geçmiş listesine ekler"""
        zaman = datetime.datetime.now().strftime("%H:%M:%S")
        tarih = datetime.datetime.now().strftime("%d.%m.%Y")
        
        islem = {
            "tarih": tarih,
            "zaman": zaman,
            "islem_turu": islem_turu,
            "algoritma": algoritma,
            "metin": metin[:30] + "..." if len(metin) > 30 else metin,
            "sonuc": sonuc[:30] + "..." if len(sonuc) > 30 else sonuc
        }
        
        self.islem_gecmisi.append(islem)
        
        # Son 50 işlemi tut
        if len(self.islem_gecmisi) > 50:
            self.islem_gecmisi.pop(0)
    
    def goster_karsilastirma(self):
        """Orijinal metin ve şifreli metni yan yana gösterir"""
        metin = self.metin_giris.get("1.0", "end-1c")
        sonuc = self.sonuc_text.get("1.0", "end-1c")
        
        if not metin or not sonuc:
            messagebox.showwarning("Uyarı", "Karşılaştırma için hem metin hem de sonuç alanları dolu olmalıdır.")
            return
        
        karsilastirma_pencere = tk.Toplevel(self.root)
        karsilastirma_pencere.title("Metin Karşılaştırma")
        karsilastirma_pencere.geometry("800x500")
        karsilastirma_pencere.configure(bg=self.bg_color)
        
        karsilastirma_frame = ttk.Frame(karsilastirma_pencere, padding=15)
        karsilastirma_frame.pack(fill="both", expand=True)
        
        # Başlık
        baslik = ttk.Label(karsilastirma_frame, text="METİN KARŞILAŞTIRMA", font=('Helvetica', 14, 'bold'))
        baslik.pack(pady=(0, 15))
        
        # İki sütunlu frame
        icerik_frame = ttk.Frame(karsilastirma_frame)
        icerik_frame.pack(fill="both", expand=True)
        
        # Orijinal metin frame
        orj_frame = ttk.LabelFrame(icerik_frame, text="Orijinal Metin")
        orj_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        orj_text = tk.Text(orj_frame, wrap="word", font=('Courier New', 11), height=15)
        orj_text.pack(fill="both", expand=True, padx=5, pady=5)
        orj_scroll = ttk.Scrollbar(orj_text, command=orj_text.yview)
        orj_text.configure(yscrollcommand=orj_scroll.set)
        orj_scroll.pack(side="right", fill="y")
        
        orj_text.insert("1.0", metin)
        orj_text.config(state="disabled")
        
        # Şifreli metin frame
        sifre_frame = ttk.LabelFrame(icerik_frame, text="Şifreli/Çözülmüş Metin")
        sifre_frame.pack(side="right", fill="both", expand=True, padx=5)
        
        sifre_text = tk.Text(sifre_frame, wrap="word", font=('Courier New', 11), height=15)
        sifre_text.pack(fill="both", expand=True, padx=5, pady=5)
        sifre_scroll = ttk.Scrollbar(sifre_text, command=sifre_text.yview)
        sifre_text.configure(yscrollcommand=sifre_scroll.set)
        sifre_scroll.pack(side="right", fill="y")
        
        sifre_text.insert("1.0", sonuc)
        sifre_text.config(state="disabled")
        
        # Karakter karakter karşılaştırma tablosu
        tablo_frame = ttk.LabelFrame(karsilastirma_frame, text="Karakter Karşılaştırma")
        tablo_frame.pack(fill="x", pady=10)
        
        # Tablo oluştur (en fazla 20 karakter)
        tablo_text = tk.Text(tablo_frame, height=3, font=('Courier New', 10))
        tablo_text.pack(fill="x", padx=5, pady=5)
        
        # Karakter karşılaştırma tablosunu doldur
        maks_uzunluk = min(len(metin), len(sonuc), 30)  # maksimum 30 karakter
        
        tablo = "Orijinal: "
        for i in range(maks_uzunluk):
            tablo += f"{metin[i]:2} "
        tablo += "\nŞifreli:  "
        for i in range(maks_uzunluk):
            tablo += f"{sonuc[i]:2} "
        
        tablo_text.insert("1.0", tablo)
        tablo_text.config(state="disabled")
        
        # Alt butonlar
        buton_frame = ttk.Frame(karsilastirma_frame)
        buton_frame.pack(fill="x", pady=10)
        
        kaydet_btn = ttk.Button(buton_frame, text="Karşılaştırmayı Kaydet", 
                             command=lambda: self.kaydet_karsilastirma(metin, sonuc))
        kaydet_btn.pack(side="left", padx=5)
        
        kapat_btn = ttk.Button(buton_frame, text="Kapat", command=karsilastirma_pencere.destroy)
        kapat_btn.pack(side="right", padx=5)
    
    def kaydet_karsilastirma(self, metin, sonuc):
        """Karşılaştırma sonucunu dosyaya kaydeder"""
        dosya_yolu = filedialog.asksaveasfilename(
            title="Karşılaştırmayı Kaydet",
            defaultextension=".txt",
            filetypes=(("Metin Dosyaları", "*.txt"), ("Tüm Dosyalar", "*.*"))
        )
        
        if not dosya_yolu:
            return
            
        try:
            with open(dosya_yolu, 'w', encoding='utf-8') as file:
                file.write(f"KRİPTOLOJİ KARŞILAŞTIRMA RAPORU\n")
                file.write(f"Algoritma: {self.algoritma_var.get()}\n")
                file.write(f"Tarih: {self.import_datetime().now().strftime('%d.%m.%Y %H:%M:%S')}\n\n")
                file.write(f"ORİJİNAL METİN:\n{metin}\n\n")
                file.write(f"ŞİFRELİ/ÇÖZÜLMÜŞ METİN:\n{sonuc}\n\n")
                
                # Karakter karşılaştırma
                file.write("KARAKTER KARŞILAŞTIRMA:\n")
                maks_uzunluk = min(len(metin), len(sonuc), 50)
                
                file.write("Orijinal: ")
                for i in range(maks_uzunluk):
                    file.write(f"{metin[i]} ")
                file.write("\nŞifreli:  ")
                for i in range(maks_uzunluk):
                    file.write(f"{sonuc[i]} ")
                
            self.durum_cubugu.config(text=f"Karşılaştırma kaydedildi: {os.path.basename(dosya_yolu)}")
        except Exception as e:
            messagebox.showerror("Hata", f"Karşılaştırma kaydedilirken hata oluştu: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="#F0F5FA")
    app = KriptolojiUI(root)
    root.mainloop() 