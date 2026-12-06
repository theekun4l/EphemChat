const h1 = document.querySelector('h1');

const copyCode = document.querySelector('.btn-1');

const copyLink = document.querySelector('.btn-2')

const params = new URLSearchParams(window.location.search);

const code = params.get('room');

h1.textContent = code;

const socket = new WebSocket(`ws://127.0.0.1:8000/ws/${code}`);

socket.onopen = () => {
            console.log('connected!!')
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
