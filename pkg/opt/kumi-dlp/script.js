const ytReady = new Promise(done => {
    window.onYouTubeIframeAPIReady = done;
});
const pyReady = new Promise(done => {
    window.addEventListener("pywebviewready", done);
});
const cb=document.getElementById("configbar")
setTheme("purpleNightDark")//preload
async function main(){
    const pwv=window.pywebview.api;
    ["downloads","appearance"].forEach(item=>{
        const button=document.createElement("button")
        button.onclick=async()=>{
            try{
                result=await pwv.openConfig(item)
            }catch(e){
                alert(`Effor: ${e}`)
            }
        }
        button.textContent=item
        cb.appendChild(button)
    })
    const vidPreview=document.getElementById("preview");
    const vidLink=document.getElementById("VideoLink");
    const ytRegex = /(?:v=|youtu\.be\/|shorts\/|embed\/|live\/)([A-Za-z0-9_-]{11})/;
    //create the downloade button :3
    try{
        const theme= await pwv.readConf("appearance","theme");
        setTheme(theme)
    }catch(e){
        alert(`Error in loading theme:\n${e}`)
    }
    const dlb=document.createElement("button")
    dlb.className="dlb"
    dlb.id="button"
    dlb.textContent="Download"
    dlb.disabled=true
    document.getElementById("main-interface").appendChild(dlb)
    vidPreview.src="./missing.html?errType=NoURL";
    vidLink.addEventListener("input", () => {
        updateLink();
    });
    function procYT(link) {
        const match = link.match(ytRegex);
        const id = match ? match[1] : null;
        console.log(`Video ID detected: ${id}`)
        var dat = {
            "thumbnailLink":`https://i.ytimg.com/vi/${id}/hqdefault.jpg`,
            "previewLink":`https://www.youtube.com/embed/${id}?enablejsapi=1`,
            "dlLink":`https://www.youtube.com/watch?v=${id}`,
            "rawID":id
        }
        return dat
    }
    function updateLink(){
        const vidDat=procYT(vidLink.value)
        if (vidDat.rawID!==null){
            vidPreview.src=vidDat.previewLink
            dlb.onclick=async()=>{
                dlb.disabled=true
                try{
                    const browser= await pwv.readConf("downloads","browser")
                    const exportLoc= await pwv.readConf("downloads","Export_loc")
                    const result = await window.pywebview.api.downloadYT(vidDat.dlLink,exportLoc,browser)
                    console.log(result)
                } catch (e) {
                    alert(`Error ${e}`) //DK if this works in pywebview. Thats what trying is for amirite
                }
                dlb.disabled=false
            }
            dlb.disabled=false
            player = new YT.Player("preview", {
            events: { onError: (e) => showScreenError(e)}
            });
        }else{
            dlb.disabled=true
            showScreenError({"data":393939,":3":":3"})
        }
    }
    function showScreenError(e){
        const ERROR_CODES = {
        393939: "NoURL", //custom errorCode
        2: "InvalidURL",
        5: "HTML", 
        100: "NoVideo",
        101: "NoEmbed",
        150: "NoEmbed",
        153: "MysteriousError",
        };
        const errType = ERROR_CODES[e.data] ?? "MysteriousError";
        vidPreview.src=`./missing.html?errType=${errType}`;
    }
}
Promise.all([ytReady, pyReady]).then(main).catch(e => alert(`Kumi fell over: ${e}`));

