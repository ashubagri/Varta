/* VARTA Google Analytics 4 + first-party page-view counter. */
(function () {
  'use strict';

  // Google Analytics 4. Keep the existing property configuration.
  var measurementId = 'G-K6Z4ZZYT9Y';
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  window.gtag('config', measurementId);
  var script = document.createElement('script');
  script.async = true;
  script.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(measurementId);
  document.head.appendChild(script);

  // First-party VARTA counter: records page path, referring domain and device class.
  // No IP address, email, name or persistent visitor identifier is collected.
  var pagePath = window.location.pathname;
  if (!pagePath.startsWith('/Varta/')) return;
  var sessionKey = 'varta_page_viewed:' + pagePath;
  try {
    if (window.sessionStorage.getItem(sessionKey)) return;
    window.sessionStorage.setItem(sessionKey, '1');
  } catch (_) {
    // Continue without browser storage; a view may be counted on each page load.
  }

  var endpoint = 'https://vwjugxvxlgatskmijkgq.supabase.co/functions/v1/varta-track-visit';
  var payload = JSON.stringify({
    page_path: pagePath,
    referrer: document.referrer || ''
  });
  try {
    fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: payload,
      keepalive: true,
      mode: 'cors',
      credentials: 'omit'
    }).catch(function () {});
  } catch (_) {}
})();
