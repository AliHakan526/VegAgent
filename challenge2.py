import os
import requests
import json
from bs4 import BeautifulSoup
from google import genai
from google.genai import types
from config import OPENAI_API_KEY

# --- AYARLAR ---

# 1. Web Sitesinden Ham Metni Çeken Fonksiyon (Gözler)
def siteyi_getir(url):
    print(f"🌍 Siteye bağlanılıyor: {url}...")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    try:
        response = requests.get(url, headers=headers, timeout=10,verify=False)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Gereksiz script ve style etiketlerini temizle
            for script in soup(["script", "style"]):
                script.extract()
                
            # Sadece metinleri al
            temiz_metin = soup.get_text(separator=' ', strip=True)
            
            # Çok uzunsa kırpalım (Gemini'nin limiti yüksek ama yine de tasarruf edelim)
            return temiz_metin[:50000] 
        else:
            print(f"❌ Bağlantı hatası: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Hata: {e}")
        return None

# 2. Gemini ile Yapılandırılmış Veriye Çeviren Fonksiyon (Beyin)
def veri_yapilandir(ham_metin, url):
    print("🧠 Gemini veriyi analiz ediyor ve JSON'a çeviriyor...")
    
    client = genai.Client(api_key=OPENAI_API_KEY)
    
    prompt = f"""
    Sen uzman bir Veri Madencisisin. Aşağıdaki web sitesi içeriğini analiz et ve 
    önemli bilgileri çıkararak saf bir JSON formatına dönüştür.
    
    URL: {url}
    
    SİTE İÇERİĞİ:
    {ham_metin[:30000]}... (devamı var)
    
    GÖREV:
    Bu içerikten şu başlıkları çıkar:
    - "baslik": Sayfanın veya ürünün ana başlığı
    - "ozet": İçeriğin kısa bir özeti (Max 2 cümle)
    - "kategori": İçeriğin tahmini kategorisi (Teknoloji, Spor, E-Ticaret vb.)
    - "anahtar_veriler": Eğer ürünse fiyatı ve özellikleri, haberse önemli kişi ve tarihler (Liste olarak)
    - "duygu_analizi": İçerik pozitif mi, negatif mi, nötr mü?
    
    ÇIKTI FORMATI:
    Sadece ve sadece JSON kodu ver. Markdown (```json) kullanma.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp", # En güçlü modelin
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json" # JSON zorlaması
            )
        )
        return response.text
    except Exception as e:
        return f"Analiz hatası: {e}"

# --- ANA PROGRAM ---
if __name__ == "__main__":
    # Test için bir link (İstersen değiştir)
    # Örn: Bir teknoloji haberi veya e-ticaret ürünü
    #url dışarıdan gelecek
    
    url = input("url giriniz")

    site_icerigi = siteyi_getir(url)
    
    if site_icerigi:
        json_veri = veri_yapilandir(site_icerigi, url)
        
        print("\n" + "="*40)
        print("📁 YAPILANDIRILMIŞ VERİ (JSON)")
        print("="*40)
        
        # JSON'ı güzel yazdıralım
        parsed = json.loads(json_veri)
        print(json.dumps(parsed, indent=4, ensure_ascii=False))
        
        # İstersen bu veriyi dosyaya kaydet
        with open("veri.json", "w", encoding="utf-8") as f:
            json.dump(parsed, f, indent=4, ensure_ascii=False)
            print("\n✅ Veri 'veri.json' dosyasına kaydedildi!")
        print(f"📍 Dosya tam olarak şuraya kaydedildi: {os.path.abspath('veri.json')}")


def challenge2_ana_islev(url):
    """Bu fonksiyon Flask tarafından çağrılacak asıl 'beyin'dir."""
    print(f"🕵️ Agent {url} için çalışmaya başladı...")
    
    site_icerigi = siteyi_getir(url)
    
    if site_icerigi:
        json_veri_str = veri_yapilandir(site_icerigi, url)
        
        try:
            # Gemini'den gelen metni Python sözlüğüne (dict) çeviriyoruz
            analiz_sonucu = json.loads(json_veri_str)
            return analiz_sonucu
        except Exception as e:
            return {"hata": f"JSON ayrıştırma hatası: {e}"}
    else:
        return {"hata": "Site içeriği çekilemedi."}