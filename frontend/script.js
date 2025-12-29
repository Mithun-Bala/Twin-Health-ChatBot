const input = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");

// Send on Enter
input.addEventListener("keydown", (e) => {
    if (e.key === "Enter") sendMessage();
});

function sendMessage() {
    const message = input.value.trim();
    if (!message) return;

    addMessage(message, "user");
    input.value = "";
    lockInput(true);

    // 🧠 Show intelligent loader
    const loader = addThinkingIndicator();

    fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
    })
    .then(res => res.json())
    .then(data => {
        loader.remove();
        typeMessage(data.reply, "bot");
        lockInput(false);
    })
    .catch(() => {
        loader.remove();
        addMessage("⚠️ System temporarily unavailable.", "bot");
        lockInput(false);
    });
}

function addMessage(text, sender) {
    const msg = document.createElement("div");  
    msg.classList.add("message", sender);
    msg.textContent = text;
    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// ✨ Typing animation for bot reply
function typeMessage(text, sender) {
    const msg = document.createElement("div");
    msg.classList.add("message", sender);
    chatBox.appendChild(msg);

    let i = 0;
    const interval = setInterval(() => {
        msg.textContent += text.charAt(i);
        i++;
        chatBox.scrollTop = chatBox.scrollHeight;
        if (i >= text.length) clearInterval(interval);
    }, 15);
}

// 🧠 Intelligent loading indicator
function addThinkingIndicator() {
    const loader = document.createElement("div");
    loader.classList.add("thinking");

    loader.innerHTML = `
        <div class="brain">🧠</div>
        <div class="thinking-text">Analyzing information…</div>
    `;

    chatBox.appendChild(loader);
    chatBox.scrollTop = chatBox.scrollHeight;
    return loader;
}

// 🔒 Lock input while bot replies
function lockInput(state) {
    input.disabled = state;
    document.querySelector(".input-area button").disabled = state;
}

// 👋 Welcome
window.onload = () => {
    addMessage(
        "👋 Hello! I’m the Twin Health AI Assistant.\n\n" +
        "You can ask about:\n" +
        "•  Program duration\n" +
        "•  Cost overview\n" +
        "•  Metabolism & lifestyle\n",
        "bot"
    );
};
