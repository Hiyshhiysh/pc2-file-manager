mod_status = document.currentScript.dataset.status
mod_id = document.currentScript.dataset.modId

console.log(mod_status, mod_id)

document.getElementById("deleteBtn").addEventListener('click', async () => {
    result = await showModal('deleteConfirm')
    if (result === 0) {
        console.log("yes");
        response = await fetch("/api/delete_mod", {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ mod_id: mod_id })  // Replace with your mod ID
        })
        data = await response.json()
        if (data.success) {
            console.log("mod begone")
            sessionStorage.setItem('reloadOnLoad', 'true');
            history.back();
        } else {
            await showModal("operationErrorNotification")
        }
    } else {
        console.log('Cancelled or No');
    }
});

document.getElementById("openFolderBtn").addEventListener('click', async () => {
    await fetch("/api/open_mod_folder", {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({mod_id: mod_id})  // Replace with your mod ID
    })
});


if (mod_status == "broken") {

    document.getElementById("fixBtn").addEventListener('click', async () => {

        response = await fetch("/api/fix_mod", {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({mod_id: mod_id})  // Replace with your mod ID
        })
        data = await response.json()

        if (data.success) {
            console.log("mod befix")
            await showModal("modFixedSuccessNotification")
            window.location.replace(data.mod_id)
        } else {
            await showModal("operationErrorNotification")
        }
        
    });

} else {

    mod_enabled = (mod_status == "enabled")
    console.log(mod_enabled)

    document.getElementById("toggleDisableBtn").addEventListener('click', async () => {

        response = await fetch("/api/set_mod_enabled", {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ mod_id: mod_id, enabled: !mod_enabled, }),  // Replace with your mod ID
        })
        data = await response.json()

        if (data.success) {
            console.log("mod betoggled",data.success)
            window.location.reload()
        } else {
            await showModal("operationErrorNotification")
        }
        
    });

}