const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("fileInput");
const resultDiv = document.getElementById("result");
const toggle = document.getElementById("themeToggle");

dropZone.onclick = () => fileInput.click();

dropZone.addEventListener("dragover", e => {
    e.preventDefault();
    dropZone.classList.add("dragover");
});

dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragover");
});

dropZone.addEventListener("drop", e => {
    e.preventDefault();
    dropZone.classList.remove("dragover");
    fileInput.files = e.dataTransfer.files;
});

toggle.onclick = () => {
    document.body.classList.toggle("dark");
    toggle.textContent =
        document.body.classList.contains("dark") ? "☀️" : "🌙";
};

function uploadFile() {
    if (!fileInput.files.length) {
        alert("Select a file first");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    fetch("/upload", { method: "POST", body: formData })
        .then(res => res.json())
        .then(data => {
            let html = `<div class="timeline">`;
            data.forEach(t => {
                html += `
                <div class="event">
                    <span class="time">${t["Start Time"]} - ${t["End Time"]}</span>
                    <strong>${t.Task}</strong>
                    <span class="badge">P${t.Priority}</span>
                </div>`;
            });
            html += `</div>`;
            resultDiv.innerHTML = html;
        });
}
