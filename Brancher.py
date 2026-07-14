from google import genai
from google.genai import types
from config import OPENAI_API_KEY

def master_router(kullanici_girdisi):
    """
    Kullanıcı girdisini analiz eder ve ilgili Ajan ID'sini (1-5) döndürür.
    Hata durumunda 0 döndürür.
    """
    client = genai.Client(api_key=OPENAI_API_KEY)
    
    system_instruction = """
    Sen bir "Master Router" (Yönlendirici) yapay zekasısın. 
    Görevin: Kullanıcının isteğini analiz etmek ve aşağıdaki 5 ajandan hangisinin bu işi yapması gerektiğine karar vermektir.
    
    AJAN LİSTESİ:
    1. ID: 1 -> Internet Araştırması: "Google'da ara", "bilgi ver", "nedir", "haberler".
    2. ID: 2 -> Web Scraping: "Linkteki veriyi çek", "URL'yi oku", "Siteyi analiz et".
    3. ID: 3 -> Excel Analizi: "Excel dosyası", "tablo", "satışlar", "ciro hesapla".
    4. ID: 4 -> PDF Analizi: "PDF dosyasını oku", "dokümanı özetle", "sözleşme analizi".
    5. ID: 5 -> Talep Yönlendirme: "Müşteri şikayeti", "destek talebi", "kızgın müşteri".
    
    KURALLAR:
    - Sadece ve sadece tek bir rakam (1, 2, 3, 4 veya 5) döndür.
    - Asla açıklama yapma.
    -eğer hangisi olduğundan emin olamazsan 1 döndür
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash", 
            contents=kullanici_girdisi,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.0
            )
        )
        
        # Temizlik: Model bazen "ID: 1" veya "Cevap 1" diyebilir. 
        # Sadece rakamları ayıklıyoruz.
        ham_cevap = response.text
        sadece_sayi = ''.join(filter(str.isdigit, ham_cevap))
        
        if sadece_sayi:
            return int(sadece_sayi)
        else:
            return 0 # Sayı bulunamazsa

    except Exception as e:
        print(f"Router Hatası: {e}")
        return 0

# --- TEST KISMI ---
if __name__ == "__main__":
    print("🤖 Router Test Modu")
    
    ornekler = [
        "Google'dan yapay zeka trendlerini bul.",      # Beklenen: 1
        "Şu linkteki ürün fiyatlarını çekip JSON yap.", # Beklenen: 2
        "Excel tablosundaki en yüksek satışı bul.",     # Beklenen: 3
        "Bu PDF dosyasının özetini çıkar.",             # Beklenen: 4
        "Bilgisayarım bozuldu, iade istiyorum!"         # Beklenen: 5
    ]
    
    for ornek in ornekler:
        sonuc = master_router(ornek)
        print(f"Girdi: '{ornek[:30]}...' -> Dönen ID: {sonuc}")