from google import genai
from google.genai import types
from config import OPENAI_API_KEY

def internetten_arastir(konu):
    print(f"🌍 '{konu}' için Google'da araştırma yapılıyor...")

    try:
        client = genai.Client(api_key=OPENAI_API_KEY)
        
        # 2. ÖZEL AYAR: 'tools' içine GoogleSearch ekliyoruz.
        # Bu satır sayesinde model internete bağlanıp arama yapıyor.
        arama_araci = types.Tool(
            google_search=types.GoogleSearch()
        )

        # 3. Modeli Çağır
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp", # veya 'gemini-2.0-flash'
            contents=f"""
            Sen uzman bir araştırmacısın. Kullanıcının sorduğu konu hakkında
            Google Arama aracını kullanarak detaylı bir rapor hazırla.
            
            KONU: {konu}
            
            Lütfen cevabında bulduğun kaynakları (linkleri) da belirt.
            """,
            config=types.GenerateContentConfig(
                tools=[arama_araci],
                response_modalities=["TEXT"]
            )
        )

        # 4. Sonuçları Yazdır
        print("\n" + "="*50)
        print("📝 ARAŞTIRMA RAPORU")
        print("="*50)
        
        # 5. Kaynakları Göster (Grounding Metadata) terminalde
        # Modelin hangi sitelerden bilgi aldığını burada görebilirsin
        if response.candidates[0].grounding_metadata.grounding_chunks:
            print("\n🔗 KULLANILAN KAYNAKLAR:")
            for chunk in response.candidates[0].grounding_metadata.grounding_chunks:
                if chunk.web and chunk.web.title:
                    print(f"- {chunk.web.title}: {chunk.web.uri}")
        return response.text

    except Exception as e:
        print(f"❌ Hata oluştu: {e}")

# --- TEST ---
if __name__ == "__main__":
    soru = input("Hangi konuyu araştırayım? (Örn: 2025 Teknoloji Trendleri): ")
    internetten_arastir(soru)