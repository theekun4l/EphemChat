const inputs = document.querySelectorAll('.code-inputs input')
const form = document.querySelector("#join-form");




inputs.forEach((input, index) => {

    input.addEventListener("input", () => {

        if (input.value && index < inputs.length - 1) {
            inputs[index + 1].focus();
        }

    });

    input.addEventListener("keydown", (event) => {

        if (event.key === "Backspace" && !input.value && index > 0) {
            inputs[index - 1].focus();
        }

    });

});


form.addEventListener("submit", async (event) => {
    event.preventDefault();
    let roomCode = "";


    inputs.forEach((input) => {
        roomCode += input.value.toUpperCase();
    });

    const res = await fetch("https://ephemchat-backend.onrender.com/join-room", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        room_code: roomCode
    })
});
    const data = await res.json();

    if (data.success){
        window.location.href = `lobby.html?room=${data.room_code}`;
    }
    else{
        alert('Room not found or unavailable. Please check the code and try again.');
    };
});

