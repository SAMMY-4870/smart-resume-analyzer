const API_BASE = "http://127.0.0.1:8000";  // backend running via uvicorn

document.getElementById("analyzeBtn").addEventListener("click", analyze);

async function analyze() {
  const resumeInput = document.getElementById("resume");
  const jdText = document.getElementById("jd").value.trim();
  const statusEl = document.getElementById("status");
  const resultBox = document.getElementById("result");
  const downloadLink = document.getElementById("downloadLink");

  if (!resumeInput.files[0]) {
    alert("Please upload a resume PDF.");
    return;
  }
  if (!jdText) {
    alert("Please paste the job description.");
    return;
  }

  statusEl.textContent = "Uploading & analyzing... please wait ⏳";
  resultBox.style.display = "none";
  downloadLink.style.display = "none";

  const formData = new FormData();
  formData.append("resume", resumeInput.files[0]);
  formData.append("jd", jdText);

  try {
    const res = await fetch(`${API_BASE}/analyze`, {
      method: "POST",
      body: formData,
    });

    if (!res.ok) {
      statusEl.textContent = "Error: " + res.status;
      return;
    }

    const data = await res.json();

    document.getElementById("score").textContent = data.score;
    document.getElementById("common").textContent = data.common.join(", ");
    document.getElementById("missing").textContent = data.missing.join(", ");
    document.getElementById("feedback").textContent = data.ai_feedback;

    resultBox.style.display = "block";
    statusEl.textContent = "Done ✅";

    // PDF download link
    const fullUrl = `${API_BASE}${data.report_url}`;
    downloadLink.href = fullUrl;
    downloadLink.style.display = "inline-block";

  } catch (err) {
    console.error(err);
    statusEl.textContent = "Something went wrong. Check console.";
  }
}
