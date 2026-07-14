document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatMessages = document.getElementById('chat-messages');

    // 1. Mesajı ekrana yazdırma fonksiyonu
    const appendMessage = (text, sender) => {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message');
        messageDiv.classList.add(sender === 'user' ? 'user-message' : 'ai-message');
        messageDiv.innerText = text;
        chatMessages.appendChild(messageDiv);
        
        // Her mesaj eklendiğinde en aşağıya kaydır
        chatMessages.scrollTop = chatMessages.scrollHeight;
    };

    // 2. Form gönderildiğinde çalışacak olay
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault(); // Sayfanın yenilenmesini durdur

        const message = userInput.value.trim();
        if (!message) return; // Boş mesaj gönderme

        // Kullanıcı mesajını arayüze ekle ve inputu temizle
        appendMessage(message, 'user');
        userInput.value = '';

        try {
            // 3. Python Flask API'sine istek gönder
            const response = await fetch('http://127.0.0.1:5000/ask', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: message })
            });

            if (response.ok) {
                const data = await response.json();
                // 4. VegAgent'tan gelen cevabı ekrana ekle
                appendMessage(data.reply, 'ai');
            } else {
                appendMessage("Hata: Sunucuya bağlanılamadı.", 'ai');
            }
        } catch (error) {
            console.error("Hata oluştu:", error);
            appendMessage("Hata: Bir bağlantı sorunu yaşandı.", 'ai');
        }
    });
});

const howToUseButton = document.getElementById('how-to-use');
const howToPage = document.getElementById("how-to-use-text");
howToUseButton.addEventListener('click', () => {
    if(howToUseButton.textContent === "Introduction"){
        howToUseButton.textContent = "Close Page";
        howToPage.classList.add("class-for-slideIn");
        howToPage.classList.remove("class-for-slideOut");
    }
    else{
        howToUseButton.textContent = "Introduction";
        howToPage.classList.add("class-for-slideOut");
        howToPage.classList.remove("class-for-slideIn");
    }
}
);