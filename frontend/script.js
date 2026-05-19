async function generateVideo() {

    const prompt = document.getElementById("prompt").value;
    const loading = document.getElementById("loading");
    const video = document.getElementById("videoPlayer");

    loading.style.display = "block";

    try {
        const response = await fetch("http://127.0.0.1:8000/generate-video", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ prompt })
        });

        const data = await response.json();

        loading.style.display = "none";

        video.src = "http://127.0.0.1:8000" + data.video_url + "?t=" + new Date().getTime();

        video.load();
        video.play();

    } catch (error) {
        loading.style.display = "none";
        alert("Error generating video!");
        console.log(error);
    }
}