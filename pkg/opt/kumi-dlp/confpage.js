const pyReady = new Promise(done => {
    window.addEventListener("pywebviewready", done);
});
setTheme("purpleNightDark")//preload
async function main(){
    const pwv=window.pywebview.api
    try{
        const theme= await pwv.readConf("appearance","theme");
        setTheme(theme)
    }catch(e){
        alert(`Error in loading theme:\n${e}`)
    }
}
Promise.all([pywebviewready]).then(main).catch(e => alert(`Kumi fell over: ${e}`));

