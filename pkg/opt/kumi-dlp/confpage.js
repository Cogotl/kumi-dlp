const pyReady = new Promise(done => {
    window.addEventListener("pywebviewready", done);
});
const app = document.getElementById("app")
setTheme("purpleNightDark")//preload
async function main(){
    const pwv=window.pywebview.api
    try{
        const theme= await pwv.readConf("appearance","theme");
        setTheme(theme)
    }catch(e){
        alert(`Error in loading theme:\n${e}`)
    }
    async function confDropdown(conf,cval,vals,dn){
        const wrapper=document.createElement("div")
        wrapper.className="optionWrapper"
        const descwiption=document.createElement("p")
        descwiption.textContent=`> ${dn} :`
        wrapper.appendChild(descwiption)
        const select =document.createElement("select")
        vals.forEach(ival=>{
            const newOp=document.createElement("option")
            newOp.textContent=ival.text
            newOp.value=ival.val
            select.appendChild(newOp)
        })
        try{
            select.value = await pwv.readConf(conf, cval)
        }catch(e){
            alert(`Error in fetching video: ${e}`)
        }
        select.addEventListener("change",async() => {
           try {
                result=await pwv.writeConf(conf,cval,select.value)
           }catch(e){
            alert(`Error in writing config: ${e}`)
           }
        });
        wrapper.appendChild(select)
        return wrapper
    }
    const params = new URLSearchParams(window.location.search);
    const confv = params.get("conf")
    if (confv=="downloads"){
        app.appendChild(await confDropdown("downloads","Export_loc",[
            {text:"Downloads folder",val:"downloads"},
            {text:"Current directory",val:"cwd"}
        ], "Save videos to"))
        app.appendChild(await confDropdown("downloads", "browser", [
            {text:"Firefox",val:"firefox"},
            {text:"Chrome",val:"chrome"},
            {text:"Chromium",val:"chromium"},
            {text: "Brave",val:"brave"},
            {text: "Opera",val:"opera"},
            {text: "Vivaldi",val:"vivaldi"},
            {text: "Whale",val:"whale"},
        ], "Cookies from"));
    }
    if (confv === "appearance") {
        app.appendChild(await confDropdown("appearance","theme",[
            {text:"Purple Night",val:"purpleNightDark"},
            {text:"Tokyo Night",val:"tokyoNightDark"},
            {text:"Catppuccin Mocha",val:"catppuccinMocha"},
            {text:"Vanilla",val:"vanilla"},
        ],"Theme (Requires reload)"));
    }
}
Promise.all([pyReady]).then(main).catch(e => alert(`Kumi fell over: ${e}`));

