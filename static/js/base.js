if (sessionStorage.getItem('reloadOnLoad') === 'true') {
    sessionStorage.removeItem('reloadOnLoad');
    location.reload();
}

function back() {
    sessionStorage.setItem("forceReload", "1");
    history.back();
}

console.log("aaaaa")
window.addEventListener("keydown", e => {
    console.log(e.key)
    if (e.key == "Escape"){
        console.log(history.length)
        setTimeout(back, 0)
    }
})

document.getElementById("topbarBackBtn").addEventListener('click', () => {
    back()
})