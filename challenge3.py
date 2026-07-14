import os
import pandas as pd
from google import genai
from config import OPENAI_API_KEY

# --- 1. ÖRNEK EXCEL OLUŞTURUCU (Test İçin) ---
def ornek_excel_olustur():
    dosya_adi = "satislar.xlsx"
    if not os.path.exists(dosya_adi):
        print(f"📄 '{dosya_adi}' bulunamadı, senin için örnek oluşturuyorum...")
        data = {
            'Tarih': ['2025-01-01', '2025-01-02', '2025-01-03', '2025-01-04', '2025-01-05'],
            'Urun': ['Laptop', 'Mouse', 'Klavye', 'Laptop', 'Monitor'],
            'Kategori': ['Elektronik', 'Aksesuar', 'Aksesuar', 'Elektronik', 'Elektronik'],
            'Adet': [5, 120, 45, 3, 10],
            'Birim_Fiyat': [25000, 500, 1500, 26000, 4000],
            'Satis_Temsilcisi': ['Ahmet', 'Ayşe', 'Mehmet', 'Ayşe', 'Ahmet']
        }
        df = pd.DataFrame(data)
        df.to_excel(dosya_adi, index=False)
        print("✅ Örnek dosya oluşturuldu!")
    return dosya_adi

# --- 2. EXCEL ANALİZ AJANI (BEYİN) ---
def excel_analiz_et(dosya_yolu):
    dosya_adi = dosya_yolu
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    dosya_yolu = os.path.join(BASE_DIR, dosya_yolu)
    print(f"\n📊 '{dosya_yolu}' dosyası okunuyor...")
    
    try:
        if not os.path.isfile(dosya_yolu):
            return f"hata: '{dosya_adi}' dosyası script dizininde bulunamadı."
        # Excel'i Oku
        uzanti = os.path.splitext(dosya_adi)[1].lower()
        if uzanti == '.csv':
            df = pd.read_csv(dosya_yolu, encoding='utf-8-sig')
        else:
            # Excel için openpyxl motorunu kullanıyoruz
            df = pd.read_excel(dosya_yolu, engine='openpyxl')
        
        # Veriyi metne çevir (Gemini okuyabilsin diye)
        # CSV formatı token tasarrufu sağlar ve model çok iyi anlar.
        veri_metni = df.to_csv(index=False)
        
        print(f"🧠 Veri ({len(df)} satır) Gemini'ye gönderiliyor...")

        client = genai.Client(api_key=OPENAI_API_KEY)
        
        prompt = f"""
        Sen uzman bir Veri Analistisin. Aşağıdaki verilerini analiz et ve soruyu cevapla.
        Cevabın profesyonel olsun, gerekiyorsa matematiksel hesaplamaları yap.
        
        VERİ SETİ:
        {veri_metni}
        
        
        Lütfen cevabı maddeler halinde ve net ver.
        """

        response = client.models.generate_content(
            model="gemini-2.0-flash-exp", 
            contents=prompt
        )

        print("-" * 50)
        print("💡 ANALİZ RAPORU:")
        print("-" * 50)
        print(response.text)
        print("-" * 50)
        return f"ANALİZ RAPORU:\n{response.text}"

    except Exception as e:
        print(f"❌ Hata: {e}")

# --- ÇALIŞTIR ---
if __name__ == "__main__":
    # Önce dosya var mı kontrol et, yoksa oluştur
    excel_dosyasi = ornek_excel_olustur()
    
    # Kullanıcıya ne sormak istediğini sor
    print("\nÖrnek Sorular:")
    print("1. En çok ciro yapan satış temsilcisi kim?")
    print("2. Hangi kategoride daha çok satış adedi var?")
    print("3. Toplam gelirimiz ne kadar?")
    
    soru = input("\nExcel hakkında ne öğrenmek istersin?: ")
    
    excel_analiz_et(excel_dosyasi, soru)