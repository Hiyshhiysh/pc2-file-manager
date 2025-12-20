document.querySelectorAll('.modBox').forEach(div => {
    div.addEventListener('click', () => {
        window.location.href = "/mods/"+div.dataset.modId
    });
});

document.getElementById("installModBtn").addEventListener("click", async () => {

    try {
        path = await pywebview.api.create_file_dialog()
        if (!path) {
            return ;
        }
        response = await fetch("/api/install_mod", {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ path: path })  // Replace with your mod ID
        })

        const data = await response.json();
        if (!data.success) {
            console.log("something ooofed")
            return ;
        }
        window.location.reload()

    } catch (err) {
        console.log("something ooofed")
    }

})