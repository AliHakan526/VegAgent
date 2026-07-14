import json
from google import genai
from google.genai import types
from config import OPENAI_API_KEY

def talep_yonlendir(gelen_mesaj):
    print(f"\n📩 Mesaj Analiz Ediliyor: '{gelen_mesaj}'...")
    
    try:
        client = genai.Client(api_key=OPENAI_API_KEY)
        
        prompt = f"""
        Sen Kurumsal bir Talep Yönlendirme Yapay Zekasısın.
        
        MEVCUT DEPARTMANLAR:
        1. TEKNIK_DESTEK
        2. MUHASEBE
        3. IK
        4. SATIS
        5. GENEL
        
        GELEN MESAJ: "{gelen_mesaj}"
        
        GÖREV: Mesajı analiz et ve aşağıdaki JSON formatında cevap ver.
        
        {{
            "departman": "...",
            "aciliyet": "...",
            "duygu_durumu": "...",
            "ozet": "..."
        }}
        """

        response = client.models.generate_content(
            model="gemini-2.0-flash-exp", 
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        # --- DÜZELTME BURADA: Temizlik Yapıyoruz ---
        ham_cevap = response.text
        # Bazen model ```json ... ``` ekler, onları siliyoruz.
        temiz_cevap = ham_cevap.replace("```json", "").replace("```", "").strip()
        return json.loads(temiz_cevap)

    except Exception as e:
        # Hata olursa düzgün bir JSON döndürüyoruz (Çift tırnaklı)
        return json.dumps({
            "departman": "HATA",
            "aciliyet": "YÜKSEK",
            "duygu_durumu": "HATA",
            "ozet": f"Sistem hatası oluştu: {str(e)}"
        }, ensure_ascii=False)

# --- TEST ---
if __name__ == "__main__":
    print("--- ROTAI AKILLI YÖNLENDİRME SİSTEMİ (v2.0) ---")
    
    while True:
        mesaj = input("\nMüşteri Mesajı (Çıkış için 'q'): ")
        if mesaj.lower() == 'q':
            break
            
        json_string = talep_yonlendir(mesaj)
        
        try:
            # Şimdi parse ediyoruz
            parsed = json.loads(json_string)
            
            print("-" * 40)
            if parsed['departman'] == "HATA":
                print(f"❌ HATA OLUŞTU: {parsed['ozet']}")
            else:
                print(f"🏢 HEDEF DEPARTMAN: {parsed.get('departman', 'Bilinmiyor')}")
                print(f"🚨 ACİLİYET:        {parsed.get('aciliyet', 'Belirlenemedi')}")
                print(f"😡 DUYGU:           {parsed.get('duygu_durumu', 'Nötr')}")
                print(f"📝 ÖZET:            {parsed.get('ozet', '')}")
            print("-" * 40)
            
        except json.JSONDecodeError:
            print("❌ JSON Format Hatası! Gelen veri bozuk.")
            print(f"Gelen Veri: {json_string}")