/* VARTA privacy-aware analytics.
 * Optional Google Analytics 4 and the first-party page counter are disabled
 * until a visitor explicitly accepts optional analytics.
 */
(function () {
  'use strict';

  var CONSENT_KEY = 'varta-optional-analytics-consent-v1';
  var measurementId = 'G-K6Z4Z7YT9Y';
  var analyticsLoaded = false;
  var counterSent = false;

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag('consent', 'default', {
    analytics_storage: 'denied',
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    functionality_storage: 'granted',
    security_storage: 'granted'
  });

  function loadGoogleAnalytics() {
    if (analyticsLoaded) return;
    analyticsLoaded = true;
    window.gtag('js', new Date());
    window.gtag('config', measurementId, { anonymize_ip: true });
    var script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(measurementId);
    document.head.appendChild(script);
  }

  function sendFirstPartyCounter() {
    if (counterSent || !window.location.pathname.startsWith('/Varta/')) return;
    counterSent = true;
    var endpoint = 'https://vwjugxvxlgatskmijkgq.supabase.co/functions/v1/varta-track-visit';
    var payload = JSON.stringify({
      page_path: window.location.pathname,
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
  }

  function saveChoice(choice) {
    try { window.localStorage.setItem(CONSENT_KEY, choice); } catch (_) {}
  }

  function applyChoice(choice) {
    var granted = choice === 'accepted';
    window.gtag('consent', 'update', {
      analytics_storage: granted ? 'granted' : 'denied',
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied'
    });
    if (granted) {
      loadGoogleAnalytics();
      sendFirstPartyCounter();
    }
    saveChoice(granted ? 'accepted' : 'rejected');
    var banner = document.getElementById('varta-consent-banner');
    if (banner) banner.hidden = true;
  }

  function showBanner() {
    var banner = document.getElementById('varta-consent-banner');
    if (!banner) return;
    banner.hidden = false;
  }

  function createBanner() {
    if (document.getElementById('varta-consent-banner')) return;
    var style = document.createElement('style');
    style.textContent = [
      '#varta-consent-banner{position:fixed;z-index:10000;left:16px;right:16px;bottom:16px;max-width:760px;margin-left:auto;padding:18px;background:#fff;border:1px solid #cbd5e1;border-radius:14px;box-shadow:0 12px 38px rgba(15,23,42,.22);color:#172033;font:15px/1.55 Arial,sans-serif}',
      '#varta-consent-banner[hidden]{display:none}',
      '#varta-consent-banner p{margin:0 0 12px}',
      '#varta-consent-banner a{color:#174b8c;text-decoration:underline}',
      '#varta-consent-banner .varta-consent-actions{display:flex;gap:9px;flex-wrap:wrap}',
      '#varta-consent-banner button{border:1px solid #174b8c;border-radius:8px;padding:9px 14px;font-weight:700;cursor:pointer}',
      '#varta-consent-accept{background:#174b8c;color:#fff}',
      '#varta-consent-reject{background:#fff;color:#174b8c}',
      '@media(max-width:520px){#varta-consent-banner{left:8px;right:8px;bottom:8px;padding:14px}}'
    ].join('');
    document.head.appendChild(style);

    var banner = document.createElement('section');
    banner.id = 'varta-consent-banner';
    banner.setAttribute('role', 'dialog');
    banner.setAttribute('aria-label', 'Optional analytics choice');
    banner.setAttribute('aria-live', 'polite');
    banner.hidden = true;

    var paragraph = document.createElement('p');
    paragraph.textContent = 'VARTA uses optional Google Analytics and a first-party page counter to understand site usage. These optional analytics stay off unless you choose Accept. You can reject them or change this choice later in Privacy.';
    var privacyLink = document.createElement('a');
    privacyLink.href = '/Varta/privacy.html';
    privacyLink.textContent = 'Read the privacy notice';
    paragraph.appendChild(document.createTextNode(' '));
    paragraph.appendChild(privacyLink);

    var actions = document.createElement('div');
    actions.className = 'varta-consent-actions';
    var accept = document.createElement('button');
    accept.id = 'varta-consent-accept';
    accept.type = 'button';
    accept.textContent = 'Accept optional analytics';
    accept.addEventListener('click', function () { applyChoice('accepted'); });
    var reject = document.createElement('button');
    reject.id = 'varta-consent-reject';
    reject.type = 'button';
    reject.textContent = 'Reject optional analytics';
    reject.addEventListener('click', function () { applyChoice('rejected'); });
    actions.appendChild(accept);
    actions.appendChild(reject);
    banner.appendChild(paragraph);
    banner.appendChild(actions);
    document.body.appendChild(banner);
  }

  function initialise() {
    createBanner();
    var stored = null;
    try { stored = window.localStorage.getItem(CONSENT_KEY); } catch (_) {}
    if (stored === 'accepted') {
      applyChoice('accepted');
    } else if (stored === 'rejected') {
      applyChoice('rejected');
    } else {
      showBanner();
    }
  }

  document.addEventListener('click', function (event) {
    var target = event.target;
    if (target && target.closest && target.closest('[data-varta-consent-settings]')) {
      event.preventDefault();
      showBanner();
    }
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initialise, { once: true });
  } else {
    initialise();
  }
})();
