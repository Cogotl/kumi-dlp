const ytReady = new Promise(done => {
    window.onYouTubeIframeAPIReady = done;
});
const pyReady = new Promise(done => {
    window.addEventListener("pywebviewready", done);
});

Promise.all([ytReady, pyReady]).then(() => {
    const vidPreview=document.getElementById("preview");
    const vidLink=document.getElementById("VideoLink");
    const ytRegex = /(?:v=|youtu\.be\/|shorts\/|embed\/|live\/)([A-Za-z0-9_-]{11})/;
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
            "dlLink":`https://www.youtube.com/watch?v=${id}`};
        return dat
    }
    function updateLink(){
        const vidDat=procYT(vidLink.value)
        vidPreview.src=vidDat.previewLink
        player = new YT.Player("preview", {
        events: { onError: (e) => showScreenError(e)}
        });
    }
    function showScreenError(e){
        const ERROR_CODES = {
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
});

