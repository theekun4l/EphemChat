const h1 = document.querySelector('h1');

const copyCode = document.querySelector('.btn-1');

const copyLink = document.querySelector('.btn-2')

const params = new URLSearchParams(window.location.search);

const code = params.get('room');

const textInput = document.querySelector('#msg-input')

const sendBtn = document.querySelector(".send");

const waitCard = document.querySelector("#wait-card");

const circles = document.querySelectorAll('.pdot');

const wait = document.querySelector('#presence-text')

const chat = document.querySelector("#chat");

const destroyed = document.querySelector("#destroyed");

const destroyedMsg = document.querySelector("#destroyed-msg");

const textMsg = document.querySelector('#msgs')

h1.textContent = code;

// to display chat 
function displayMessage(value, type){
    const bubble = document.createElement('div');

    bubble.classList.add('bubble', type);

    bubble.textContent = value;

    textMsg.appendChild(bubble);

    textMsg.scrollTop = textMsg.scrollHeight;
}

const socket = new WebSocket( `wss://ephemchat-backend.onrender.com/ws/${code}`);

window.addEventListener("beforeunload", () => {
    console.log("Page is unloading");
    socket.close();
});

socket.onopen = () => {
            console.log('connected!!')
        };

socket.onmessage = (event) => {
    const data = JSON.parse(event.data);

    if (data.type === "presence") {
        if (data.status === "joined") {
            console.log("Partner joined!");
            waitCard.classList.add("gone");
            setTimeout(() => {
                waitCard.remove();
            }, 500);
            
            circles[1].classList.add('on')
            wait.textContent ='Partner'
            
            textInput.disabled = false;
            sendBtn.disabled = false;
            textInput.placeholder = 'Type a message...'

        }
    }
    if (data.type === 'room'){
        if(data.status === 'destroyed'){
            chat.hidden = true;
            destroyed.hidden = false;
            destroyedMsg.textContent = data.message;
        }
    }
    if (data.type === "message") {
        renderMessage(data.text, "received");
    }
};

socket.onclose = (event) => {
    console.log("WebSocket disconnected");
    console.log("Code:", event.code);
    console.log("Reason:", event.reason);
};

socket.onerror = (error) => {
    console.log("WebSocket error:", error);
};

copyCode.addEventListener("click", async () => {
    await navigator.clipboard.writeText(code);
    copyCode.textContent = 'code copied!!'
});
copyLink.addEventListener("click", async () => {
    await navigator.clipboard.writeText(`Hey! Join me on EphemChat.

Your room code is: ${code}

Join here: http://127.0.0.1:3000/Frontend/templates/join.html`);
    copyLink.textContent = 'link copied!!'
});

sendBtn.addEventListener('click', (event) => {
    event.preventDefault();

    if (textInput.value.trim()) {
        displayMessage(textInput.value, 'me');
        textInput.value = '';
    }
});