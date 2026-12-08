const createRoom = document.querySelector('.btn1')

console.log(createRoom);

createRoom.addEventListener('click', async () => {

    try {
        const response = await fetch("https://ephemchat-backend.onrender.com/create-room", {
            method: "POST",
        });

        if (!response.ok) {
            throw new Error(`API Error: ${response.status}`);
        }

        const data = await response.json();

        console.log('redirecting....')
        window.location.href = `lobby.html?room=${data.room_code}`;

    } 
    catch (error) {
        console.log(error);
    }

});



