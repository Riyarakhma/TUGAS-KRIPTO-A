// Tab switching
document.querySelectorAll('.tab').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
  });
});

// Set output
function setOut(id, text, isErr = false) {
  const el = document.getElementById(id);
  el.textContent = text;
  el.className = 'out' + (isErr ? ' err' : ' flash');
  if (!isErr) setTimeout(() => el.classList.remove('flash'), 1200);
}

// Copy
function cp(id) {
  navigator.clipboard.writeText(document.getElementById(id).textContent);
}

// Clear panel
function clr(prefix) {
  document.querySelectorAll(`[id^="${prefix}-"], [id^="${prefix.replace('-','')}"]`).forEach(el => {
    if (el.tagName === 'TEXTAREA' || (el.tagName === 'INPUT' && el.type === 'text')) el.value = '';
    if (el.classList.contains('out')) { el.textContent = '—'; el.className = 'out'; }
  });
}

// Main API caller
async function send(cipher, mode) {
  let body = {}, resultId = '';

  if (cipher === 'vigenere') {
    body = { text: document.getElementById('vig-text').value, key: document.getElementById('vig-key').value, mode };
    resultId = 'vig-result';

  } else if (cipher === 'affine') {
    body = { text: document.getElementById('aff-text').value, a: document.getElementById('aff-a').value, b: document.getElementById('aff-b').value, mode };
    resultId = 'aff-result';

  } else if (cipher === 'playfair') {
    body = { text: document.getElementById('pf-text').value, key: document.getElementById('pf-key').value, mode };
    resultId = 'pf-result';

  } else if (cipher === 'hill') {
    body = {
      text: document.getElementById('hil-text').value,
      matrix: [
        [+document.getElementById('h00').value, +document.getElementById('h01').value],
        [+document.getElementById('h10').value, +document.getElementById('h11').value]
      ],
      mode
    };
    resultId = 'hil-result';

  } else if (cipher === 'enigma') {
    body = {
      text: document.getElementById('eng-text').value,
      rotors: [+document.getElementById('er0').value, +document.getElementById('er1').value, +document.getElementById('er2').value],
      positions: [
        (document.getElementById('ep0').value.toUpperCase().charCodeAt(0) || 65) - 65,
        (document.getElementById('ep1').value.toUpperCase().charCodeAt(0) || 65) - 65,
        (document.getElementById('ep2').value.toUpperCase().charCodeAt(0) || 65) - 65,
      ],
      plugboard: document.getElementById('eng-plug').value,
      mode: 'process'
    };
    resultId = 'eng-result';
  }

  setOut(resultId, 'Memproses...');

  try {
    const res  = await fetch(`/api/${cipher}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });
    const data = await res.json();

    if (data.status === 'ok') {
      setOut(resultId, data.result);
    } else {
      setOut(resultId, 'ERROR: ' + data.message, true);
    }
  } catch (e) {
    setOut(resultId, '❌ Server tidak berjalan. Jalankan: python app.py', true);
  }
}

// Playfair live matrix preview
function previewMatrix() {
  const key = document.getElementById('pf-key').value.toUpperCase().replace(/J/g,'I').replace(/[^A-Z]/g,'');
  if (!key) { document.getElementById('pf-matrix').textContent = 'Masukkan kunci...'; return; }
  const seen = [];
  for (const ch of key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ') {
    if (!seen.includes(ch)) seen.push(ch);
  }
  const rows = [];
  for (let i = 0; i < 5; i++) rows.push(seen.slice(i*5, i*5+5).join('  '));
  document.getElementById('pf-matrix').innerHTML = rows.join('<br>');
}