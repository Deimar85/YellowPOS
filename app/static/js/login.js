const splash = document.getElementById('splash');
const login = document.getElementById('login');
//const dashboard = document.getElementById('dashboard');
const pinInput = document.getElementById('pinInput');
const buttons = document.querySelectorAll('.keypad button[data-value]');
const clearBtn = document.getElementById('clear');
const enterBtn = document.getElementById('enter');
const datetimeEl = document.getElementById('datetime');
//const dashTimeEl = document.getElementById('dashTime');

// === CARGA → LOGIN (3 seg) ===
setTimeout(() => {
  splash.style.opacity = '0';
  setTimeout(() => {
    splash.style.display = 'none';
    login.style.display = 'flex';
    updateTime();
  }, 1000);
}, 3000);

// === RELOJ EN VIVO (Colombia) ===
function updateTime() {
  const now = new Date();
  const options = {
    weekday: 'long', year: 'numeric', month: 'long', day: 'numeric',
    hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: true,
    timeZone: 'America/Bogota'
  };
  let formatted = now.toLocaleDateString('es-CO', options)
    .replace(',', '').replace(/\./g, '')
    .replace('a. m.', 'a.m.').replace('p. m.', 'p.m.');
  formatted = formatted.charAt(0).toUpperCase() + formatted.slice(1);
  datetimeEl.textContent = formatted;
  //dashTimeEl.textContent = formatted;
}
setInterval(updateTime, 1000);

// === TECLADO ===
buttons.forEach(btn => btn.addEventListener('click', () => {
  if (pinInput.value.length < 4) {
    pinInput.value += btn.dataset.value;
  }
}));

clearBtn.addEventListener('click', () => {
  pinInput.value = pinInput.value.slice(0, -1);
});
/*
enterBtn.addEventListener('click', () => {
  const pin = pinInput.value;
  if (pin === '1234') {
    login.style.display = 'none';
    dashboard.style.display = 'block';
  } else if (pin.length === 4) {
    alert('PIN incorrecto.');
    pinInput.value = '';
  } else if (pin.length > 0) {
    alert('Ingresa un PIN de 4 dígitos.');
  }
});
*/
// Bloquear entrada manual
pinInput.addEventListener('keydown', e => e.preventDefault());
pinInput.addEventListener('paste', e => e.preventDefault());

// === LOGOUT ===
function logout() {
  if (confirm('¿Cerrar sesión?')) {
    dashboard.style.display = 'none';
    login.style.display = 'flex';
    pinInput.value = '';
  }
}