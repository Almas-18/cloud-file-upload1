const form = document.getElementById("uploadForm");
const fileInput = document.getElementById("fileInput");
const status = document.getElementById("status");

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const file = fileInput.files[0];
  const formData = new FormData();
  formData.append("file", file);

  status.textContent = "Uploading...";

  const res = await fetch("http://localhost:5000/upload", {
    method: "POST",
    body: formData,
  });

  const data = await res.json();
  if (res.ok) {
    status.textContent = `✅ Uploaded: ${data.url}`;
  } else {
    status.textContent = `❌ Error: ${data.error}`;
  }
});
