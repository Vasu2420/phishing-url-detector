document.getElementById('checkBtn').addEventListener('click', async () => {
const url = document.getElementById('urlInput').value.trim();
const resDiv = document.getElementById('result');
resDiv.style.display = 'none';
if (!url) { alert('Enter a URL'); return; }


resDiv.innerText = 'Checking...';
resDiv.style.display = 'block';


try {
const r = await fetch('/api/predict', {
method: 'POST',
headers: {'Content-Type': 'application/json'},
body: JSON.stringify({url})
});
const data = await r.json();
if (r.ok) {
const pct = (data.phishing_probability * 100).toFixed(2);
resDiv.innerHTML = `<p><b>URL:</b> ${data.url}</p>
<p><b>Prediction:</b> ${data.is_phishing ? '⚠️ Phishing' : '✅ Safe'}</p>
<p><b>Confidence:</b> ${pct}%</p>`;
resDiv.style.borderLeft = data.is_phishing ? '5px solid #e11d48' : '5px solid #10b981';
} else {
resDiv.innerText = data.error || 'Error';
}
} catch (err) {
resDiv.innerText = 'Request failed';
console.error(err);
}
});