import os
import json
from google import genai
from google.genai import types
from pypdf import PdfReader
from config import OPENAI_API_KEY

def pdf_analiz_et(sentence):
    words = sentence.split()
    for word in words:
        if word.endswith(".pdf"):
            PDF_DOSYA_ADI = word
    # 1. Dosya Yolu Ayarı (Sadece script ile aynı dizine bakar)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    TAM_YOL = os.path.join(BASE_DIR, PDF_DOSYA_ADI)
    
    try:
        # 2. Dosya Kontrolü
        if not os.path.isfile(TAM_YOL):
            return {"hata": f"'{PDF_DOSYA_ADI}' dosyası script dizininde bulunamadı."}

        # 3. PDF Okuma
        reader = PdfReader(TAM_YOL)
        tum_metin = ""
        for sayfa in reader.pages:
            metin = sayfa.extract_text()
            if metin:
                tum_metin += metin + "\n"
        
        if not tum_metin.strip():
            return {"hata": "PDF içeriği boş veya okunamıyor."}

        # 4. Gemini Bağlantısı
        client = genai.Client(api_key=OPENAI_API_KEY)
        
        # JSON formatını zorlamak için promptu güncelliyoruz
        prompt = f"""
        Aşağıdaki doküman metnine dayanarak soruyu cevapla.
        Cevabını mutlaka şu JSON formatında ver:
        {{
            "analiz_sonucu": "sorunun detaylı cevabı",
            "karakter_sayisi": {len(tum_metin)},
            "dosya_adi": "{PDF_DOSYA_ADI}"
        }}

        DOKÜMAN METNİ:
        {tum_metin[:30000]}  # Gemini limiti için gerekirse kırpma
        """

        response = client.models.generate_content(
            model="gemini-2.0-flash", # Not: 2.5 pro henüz yaygın değilse 2.0 flash en hızlısıdır
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json" # JSON zorlaması
            )
        )

        # 5. Sonucu JSON olarak döndür
        return json.loads(response.text)

    except Exception as e:
        return {"hata": f"Sistem hatası: {str(e)}"}

# --- TEST (MAIN) ---
if __name__ == "__main__":
    dosya = "test.pdf" # Aynı dizinde olduğundan emin ol
    soru = "Bu belgenin özeti nedir?"
    
    sonuc = pdf_analiz_et(dosya, soru)
    
    # JSON formatında ekrana basıyoruz
    print(json.dumps(sonuc, indent=4, ensure_ascii=False))