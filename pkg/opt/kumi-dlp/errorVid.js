
async function getErrMessage(){
    const res = await fetch("./dat/errmap.json");
    const errMap = await res.json();
    const errMessage = document.getElementById("errMessage")
    const params = new URLSearchParams(window.location.search);
    errType=params.get("errType");
    if (Object.keys(errMap).includes(errType)) {
        errMessage.textContent=errMap[errType]
    } else {
        errMessage.textContent="Unkown error."
    }
}
window.addEventListener("load", () => {
    getErrMessage()
});