/* Новогодняя акция: состояние, плашка над шапкой, счётчик мест, экран «спасибо».
 * Настройки — в promo-config.js. Блок акции и страница /novyj-god/ собираются
 * скриптом _notes/promo/build.py из одного шаблона. */
(function () {
  'use strict';
  var cfg = window.KOTOMATIKA_PROMO || {};
  var BAR_KEY = 'kotomatika_ny_bar_closed_2026';
  var MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'];

  function plural(n, one, few, many) {
    var a = Math.abs(n) % 100, b = a % 10;
    if (a > 10 && a < 20) return many;
    if (b > 1 && b < 5) return few;
    if (b === 1) return one;
    return many;
  }
  function humanDate(iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(iso || ''));
    return m ? Number(m[3]) + '\u00a0' + MONTHS[Number(m[2]) - 1] : '';
  }
  // Сегодняшняя дата по Москве (UTC+3) в виде ГГГГ-ММ-ДД.
  function todayMsk() {
    return new Date(Date.now() + 3 * 3600 * 1000).toISOString().slice(0, 10);
  }

  var total = Number(cfg.placesTotal) || 0;
  var left = Math.max(0, Number(cfg.placesLeft) || 0);
  var isOpen = cfg.state === 'active' && left > 0 && !!cfg.applyDeadline && todayMsk() <= cfg.applyDeadline;
  document.documentElement.setAttribute('data-promo', isOpen ? 'open' : 'closed');

  function fill() {
    var placesWord = plural(left, 'место', 'места', 'мест');
    var setAll = function (sel, text) {
      document.querySelectorAll(sel).forEach(function (el) { el.textContent = text; });
    };
    setAll('[data-promo-left]', String(left));
    setAll('[data-promo-total]', String(total));
    setAll('[data-promo-places-word]', plural(total, 'места', 'мест', 'мест'));
    setAll('[data-promo-left-word]', placesWord);
    setAll('[data-promo-deadline]', humanDate(cfg.applyDeadline));
    setAll('[data-promo-month]', String(cfg.lessonsMonth || ''));

    document.querySelectorAll('.promo-open').forEach(function (el) { el.hidden = !isOpen; });
    document.querySelectorAll('.promo-closed').forEach(function (el) { el.hidden = isOpen; });
    document.querySelectorAll('[data-promo-reviews]').forEach(function (el) { el.hidden = !cfg.showReviews; });
  }

  function addBar() {
    if (!isOpen) return;
    if (/^\/(thanks|novyj-god\/usloviya)\b/.test(window.location.pathname)) return;
    try { if (localStorage.getItem(BAR_KEY) === '1') return; } catch (_) {}
    if (document.querySelector('.promo-bar')) return;

    var href = /^\/novyj-god\/?$/.test(window.location.pathname) ? '#new-year' : '/novyj-god/';
    var bar = document.createElement('div');
    bar.className = 'promo-bar';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Новогодняя акция');
    bar.innerHTML =
      '<div class="container promo-bar-in">' +
        '<a class="promo-bar-link" href="' + href + '" data-metrika-goal="promo_banner_click">' +
          '<span><b>Новогодний подарок:</b> бесплатная диагностика и 3 занятия в группе. Взамен мы просим лишь видеоотзыв. ' +
          'Заявки до ' + humanDate(cfg.applyDeadline) + '. ' +
          'Осталось&nbsp;' + left + '&nbsp;из&nbsp;' + total + '&nbsp;' + plural(total, 'места', 'мест', 'мест') + '</span>' +
          '<span class="promo-bar-more">Подробнее<span aria-hidden="true"> →</span></span>' +
        '</a>' +
        '<button type="button" class="promo-bar-close" aria-label="Скрыть новогоднюю плашку">×</button>' +
      '</div>';
    bar.querySelector('.promo-bar-close').addEventListener('click', function () {
      try { localStorage.setItem(BAR_KEY, '1'); } catch (_) {}
      bar.remove();
    });
    document.body.insertBefore(bar, document.body.firstChild);
  }

  // Экран «спасибо» для заявок акции: /thanks/?promo=1
  function thanksVariant() {
    if (!/^\/thanks\/?/.test(window.location.pathname)) return;
    if (new URLSearchParams(window.location.search).get('promo') !== '1') return;
    document.documentElement.classList.add('is-promo-thanks');
    document.querySelectorAll('[data-thanks-regular]').forEach(function (el) { el.hidden = true; });
    document.querySelectorAll('[data-thanks-promo]').forEach(function (el) { el.hidden = false; });
  }

  function init() { fill(); addBar(); thanksVariant(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
