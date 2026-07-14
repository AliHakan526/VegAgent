# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS # ÖNEMLİ: JS ile bağlantı için gerekli
from challenge2 import challenge2_ana_islev
from challeng4 import pdf_analiz_et
from challenge3 import excel_analiz_et
from challenge1 import internetten_arastir
from challange5 import talep_yonlendir
from Brancher import master_router

app = Flask(__name__)
CORS(app) # Farklı portlardan gelen isteklere izin verir

@app.route('/ask', methods=['POST'])
def ask_agent():
    data = request.json
    user_message = data.get("message")
    if not user_message:
        return jsonify({"reply": "Lütfen bir girdi verin."})
    flag =  master_router(user_message)

    match flag:
        case 1:
            ai_response = internetten_arastir(user_message)
        case 2:
            sonuc = challenge2_ana_islev(user_message)
            if isinstance(sonuc, list):
                sonuc = sonuc[0] if len(sonuc) > 0 else {"hata": "Boş liste döndü"}

            ai_response = (
                f"📌 **Başlık:** {sonuc.get('baslik', 'Yok')}\n"
                f"📝 **Özet:** {sonuc.get('ozet', 'Yok')}\n"
                f"🏷️ **Kategori:** {sonuc.get('kategori', 'Yok')}\n"
                f"📊 **Anahtar Veriler:** {sonuc.get('anahtar_veriler', 'Yok')}\n"
                f"😊 **Duygu Durumu:** {sonuc.get('duygu_analizi', 'Yok')}\n"
            )
        case 3:
            ai_response = excel_analiz_et(user_message)
        case 4:
            sonuc = pdf_analiz_et(user_message)
            if isinstance(sonuc, list):
                sonuc = sonuc[0] if len(sonuc) > 0 else {"hata": "Boş liste döndü"}

            ai_response = (
                f"📄 **Dosya Adı:** {sonuc.get('dosya_adi', 'Bilinmiyor')}\n"
                f"📏 **Karakter Sayısı:** {sonuc.get('karakter_sayisi', 0)}\n"
                f"🔍 **Analiz Sonucu:**\n{sonuc.get('analiz_sonucu', 'Analiz içeriği alınamadı.')}"
                f"\n{sonuc.get('hata',' ')}"
            )
        case 5:
            sonuc = talep_yonlendir(user_message)
            if isinstance(sonuc, list):
                sonuc = sonuc[0] if len(sonuc) > 0 else {"hata": "Boş liste döndü"}
            ai_response = (
                f"🏢 **Departman:** {sonuc.get('departman', 'Belirlenemedi')}\n"
                f"🚨 **Aciliyet:** {sonuc.get('aciliyet', 'Normal')}\n"
                f"🎭 **Duygu Durumu:** {sonuc.get('duygu_durumu', 'Nötr')}\n"
                f"📝 **Özet:**\n{sonuc.get('ozet', 'Özet içeriği mevcut değil.')}"
            )
    
    return jsonify({"reply": ai_response})
    

if __name__ == '__main__':
    app.run(port=5000, debug=True)