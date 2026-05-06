// ── TOAST ──
function showToast(msg, type = 'success') {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = `toast show ${type}`;
  setTimeout(() => t.className = 'toast', 3000);
}

// ── GLOBAL SEARCH ──
const STATION_NAMES = [
  { name: "Gangotri",        url: "/map" },
  { name: "Haridwar",        url: "/map" },
  { name: "Kanpur",          url: "/map" },
  { name: "Allahabad",       url: "/map" },
  { name: "Varanasi Central",url: "/map" },
  { name: "Patna Riverbank", url: "/map" },
  { name: "Bhagalpur",       url: "/map" },
  { name: "Kolkata Ghats",   url: "/map" },
];

const searchInput    = document.getElementById('globalSearch');
const searchDropdown = document.getElementById('searchDropdown');

if (searchInput) {
  searchInput.addEventListener('input', () => {
    const q = searchInput.value.trim().toLowerCase();
    if (!q) { searchDropdown.classList.remove('open'); return; }
    const matches = STATION_NAMES.filter(s => s.name.toLowerCase().includes(q));
    if (!matches.length) { searchDropdown.classList.remove('open'); return; }
    searchDropdown.innerHTML = matches.map(s =>
      `<div class="search-result" onclick="window.location='${s.url}'">${s.name}</div>`
    ).join('');
    searchDropdown.classList.add('open');
  });

  document.addEventListener('click', e => {
    if (!e.target.closest('.search-bar')) searchDropdown.classList.remove('open');
  });
}

// ── AUTO-REFRESH ALERT BADGE ──
function refreshAlertCount() {
  fetch('/api/alerts').then(r => r.json()).then(alerts => {
    const badge = document.querySelector('.notif-badge');
    if (badge) badge.textContent = alerts.length;
  });
}
setInterval(refreshAlertCount, 30000);

// ── LIVE DATA REFRESH (dashboard only) ──
if (document.getElementById('trendChart')) {
  setInterval(() => {
    // Reload trend on a 60s timer to simulate live updates
    if (typeof loadTrend === 'function') loadTrend();
  }, 60000);
}
