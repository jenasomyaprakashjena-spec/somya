document.addEventListener('DOMContentLoaded', () => {
    const chatWidget = document.createElement('div');
    chatWidget.innerHTML = `
        <div id="chat-container" class="chat-container minimized">
            <div class="chat-header" id="chat-toggle">
                <span>Chat with AI</span>
                <button id="minimize-btn">−</button>
            </div>
            <div class="chat-body" id="chat-body">
                <div class="chat-messages" id="chat-messages">
                    <div class="message bot">
                        Hello! I'm Somya's AI assistant. Ask me anything about his resume or skills.
                    </div>
                </div>
                <div class="chat-input-area">
                    <input type="text" id="chat-input" placeholder="Type a message..." />
                    <button id="send-btn">➤</button>
                </div>
            </div>
        </div>
        <button id="chat-fab" class="chat-fab">💬</button>
    `;
    document.body.appendChild(chatWidget);

    const chatContainer = document.getElementById('chat-container');
    const chatToggle = document.getElementById('chat-toggle');
    const chatFab = document.getElementById('chat-fab');
    const minimizeBtn = document.getElementById('minimize-btn');
    const chatInput = document.getElementById('chat-input');
    const sendBtn = document.getElementById('send-btn');
    const chatMessages = document.getElementById('chat-messages');

    // Toggle Chat visibility
    function toggleChat() {
        chatContainer.classList.toggle('minimized');
        if (chatContainer.classList.contains('minimized')) {
            chatContainer.style.display = 'none';
            chatFab.style.display = 'flex';
        } else {
            chatContainer.style.display = 'flex';
            chatFab.style.display = 'none';
            chatInput.focus();
        }
    }

    chatFab.addEventListener('click', toggleChat);
    minimizeBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        toggleChat();
    });
    chatToggle.addEventListener('click', toggleChat);

    // Send Message
    async function sendMessage() {
        const message = chatInput.value.trim();
        if (!message) return;

        // Add user message
        addMessage(message, 'user');
        chatInput.value = '';

        // Show loading
        const loadingId = addMessage('Typing...', 'bot', true);

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: message })
            });

            const data = await response.json();

            // Remove loading
            const loadingMsg = document.getElementById(loadingId);
            if (loadingMsg) loadingMsg.remove();

            if (data.error) {
                addMessage('Error: ' + data.error, 'bot');
            } else {
                addMessage(data.reply, 'bot');
            }
        } catch (error) {
            console.error('Error:', error);
            const loadingMsg = document.getElementById(loadingId);
            if (loadingMsg) loadingMsg.remove();
            addMessage('Sorry, something went wrong. Is the server running?', 'bot');
        }
    }

    sendBtn.addEventListener('click', sendMessage);
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });

    function addMessage(text, sender, isLoading = false) {
        const msgDiv = document.createElement('div');
        msgDiv.classList.add('message', sender);
        if (isLoading) {
            msgDiv.id = 'loading-' + Date.now();
            msgDiv.classList.add('loading');
        }
        msgDiv.textContent = text;
        chatMessages.appendChild(msgDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return msgDiv.id;
    }
});
