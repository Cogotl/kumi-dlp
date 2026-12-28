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
        "previewLink":`https://www.youtube.com/embed/${id}`,
        "dlLink":`https://www.youtube.com/watch?v=${id}`};
    return dat
}
function updateLink(){
    const vidDat=procYT(vidLink.value)
    vidPreview.src=vidDat.previewLink
    
}
//TODO: add button & link to python script (yt-dlp backend)