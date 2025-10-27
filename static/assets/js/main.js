(function () {

  const form = document.querySelector('#bookingForm');
  const priceEl = document.querySelector('#price');
  const backToTop = document.querySelector('#backToTop');
  const downloadICS = document.querySelector('#downloadICS');
  const previewEmail = document.querySelector('#previewEmail');
  const cookieBanner = document.querySelector('#cookieBanner');
  const acceptCookies = document.querySelector('#acceptCookies');
  const rejectCookies = document.querySelector('#rejectCookies');

  function formatCurrency(uah) {
    return new Intl.NumberFormat('uk-UA', { style: 'currency', currency: 'UAH', maximumFractionDigits: 0 }).format(uah);
  }

  function diffNights(ci, co) {
    const ms = new Date(co) - new Date(ci);
    return Math.max(0, Math.ceil(ms / (1000 * 60 * 60 * 24)));
  }

  function updatePrice() {
    const ci = document.querySelector('#checkin').value;
    const co = document.querySelector('#checkout').value;
    const nights = ci && co ? diffNights(ci, co) : 0;
    const basePerNight = 2500;
    const total = nights > 0 ? nights * basePerNight : 0;
    priceEl.textContent = nights > 0 ? `${formatCurrency(total)} / ${nights} ноч.` : '—';
  }

  (function initDates() {
    const ci = document.querySelector('#checkin');
    const co = document.querySelector('#checkout');
    if (!ci || !co) return;
    const today = new Date();
    const toISO = (d) => d.toISOString().slice(0, 10);
    ci.min = toISO(today);
    const tomorrow = new Date(today.getTime() + 86400000);
    co.min = toISO(tomorrow);
    if (!ci.value) ci.value = toISO(today);
    if (!co.value) co.value = toISO(tomorrow);
    updatePrice();
    ci.addEventListener('change', () => {
      const start = new Date(ci.value);
      const next = new Date(start.getTime() + 86400000);
      co.min = toISO(next);
      if (new Date(co.value) <= start) co.value = toISO(next);
      updatePrice();
    });
    co.addEventListener('change', updatePrice);
  })();

  ['checkin', 'checkout'].forEach(id => {
    const el = document.querySelector(`#${id}`);
    if (el) el.addEventListener('change', updatePrice);
  });

  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      const ci = document.querySelector('#checkin').value;
      const co = document.querySelector('#checkout').value;
      const guestName = (document.querySelector('#guestName').value || '').trim();
      const guestEmail = (document.querySelector('#guestEmail').value || '').trim();
      if (!guestName || !guestEmail) {
        alert('Вкажіть імʼя та email.');
        return;
      }
      const adults = parseInt(document.querySelector('#adults').value, 10) || 1;
      const children = parseInt(document.querySelector('#children').value, 10) || 0;
      if (adults > 2 || (adults === 2 && children > 0)) {
        alert('Макс. місткість: 2 дорослих. Діти можливі лише якщо дорослих < 2.');
        return;
      }
      const nights = diffNights(ci, co);
      if (!ci || !co || nights <= 0) {
        alert('Оберіть коректні дати заїзду та виїзду.');
        return;
      }
      document.querySelector('#confirmation').classList.remove('hidden');
      document.querySelector('#confirmText').textContent = `Бронювання на ${nights} ноч. підтверджено. Ваучер надіслано.`;
      window.location.hash = 'confirmation';

      if (downloadICS) {
        downloadICS.dataset.checkin = ci;
        downloadICS.dataset.checkout = co;
      }
      if (previewEmail) {
        previewEmail.dataset.checkin = ci;
        previewEmail.dataset.checkout = co;
        previewEmail.dataset.nights = String(nights);
        previewEmail.dataset.name = guestName;
        previewEmail.dataset.email = guestEmail;
      }

      const code = `TB-${Math.random().toString(16).slice(2, 8).toUpperCase()}`;
      const booking = { code, guestName, guestEmail, checkin: ci, checkout: co, nights, status: 'confirmed', createdAt: new Date().toISOString() };
      const all = JSON.parse(localStorage.getItem('tb_bookings') || '[]');
      all.push(booking);
      localStorage.setItem('tb_bookings', JSON.stringify(all));
      document.querySelector('#confirmText').textContent += ` Код: ${code}`;
    });
  }

  if (backToTop) {
    backToTop.addEventListener('click', function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

})();
