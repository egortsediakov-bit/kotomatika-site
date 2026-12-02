(function () {
  var form = document.getElementById('gapQuiz');
  if (!form) return;
  var box = document.getElementById('quizResult');
  var err = document.getElementById('quizError');
  var TOTAL = form.querySelectorAll('.quiz-q').length;

  function goal(name, params) {
    try { if (typeof window.ym === 'function') window.ym(112505956, 'reachGoal', name, params || {}); } catch (e) {}
  }

  var RESULTS = [
    { max: 5, tag: 'Серьёзных признаков нет',
      title: 'Похоже, с базой всё в порядке',
      text: 'Явных признаков пробелов мало. Если ребёнку интересно и хочется задач посложнее, попробуйте олимпиадную математику — она хорошо развивает мышление.',
      tips: ['Хвалите за решённые сложные задачи, а не только за оценки.', 'Время от времени просите объяснить решение вам — это закрепляет понимание.', 'Если ребёнку скучно на уроках, присмотритесь к олимпиадным задачам.'] },
    { max: 11, tag: 'Есть отдельные признаки',
      title: 'Возможно, есть отдельные пробелы',
      text: 'Часть ответов говорит о том, что какие-то темы усвоены не до конца. Пока это не мешает сильно, но со временем пробелы накапливаются — лучше найти их сейчас.',
      tips: ['Дайте 2–3 задачи из тем прошлого года и посмотрите, где начинаются ошибки.', 'Попросите объяснить решение: где появляется «ну тут как-то так», там и пробел.', 'Занимайтесь понемногу, но регулярно: 20–30 минут несколько раз в неделю.'] },
    { max: 99, tag: 'Много признаков',
      title: 'Скорее всего, пробелы мешают двигаться дальше',
      text: 'Многие ответы указывают на пропущенные звенья в цепочке знаний. Новые темы держатся на старых, поэтому без возврата к пропущенному ребёнку будет всё труднее. Хорошая новость: это поправимо.',
      tips: ['Не ругайте за оценки — сейчас важнее вернуть уверенность.', 'Начните с поиска пробела, а не с текущей темы: идите от новых тем к старым.', 'Если сложно сделать это самим, обратитесь к преподавателю, который начнёт с диагностики.'] }
  ];

  var started = false;
  form.addEventListener('change', function () {
    if (!started) { started = true; goal('quiz_start'); }
    err.hidden = true;
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var score = 0, left = [];
    for (var i = 0; i < TOTAL; i++) {
      var picked = form.querySelector('input[name="q' + i + '"]:checked');
      var fs = form.querySelector('.quiz-q[data-q="' + i + '"]');
      if (!picked) { left.push(i + 1); fs.classList.add('is-missing'); }
      else { score += Number(picked.value); fs.classList.remove('is-missing'); }
    }
    if (left.length) {
      document.getElementById('quizLeft').textContent = left.join(', ');
      err.hidden = false;
      form.querySelector('.quiz-q.is-missing').scrollIntoView({behavior: 'smooth', block: 'center'});
      return;
    }
    var r = RESULTS.filter(function (x) { return score <= x.max; })[0];
    document.getElementById('qrEyebrow').textContent = r.tag + ' · ' + score + ' из ' + (TOTAL * 2) + ' баллов';
    document.getElementById('qrTitle').textContent = r.title;
    document.getElementById('qrText').textContent = r.text;
    document.getElementById('qrTips').innerHTML = r.tips.map(function (t) { return '<li>' + t + '</li>'; }).join('');
    box.className = 'quiz-result level-' + RESULTS.indexOf(r);
    form.hidden = true;
    box.hidden = false;
    box.focus();
    window.scrollTo({top: box.getBoundingClientRect().top + window.scrollY - 110, behavior: 'smooth'});
    goal('quiz_result', {level: RESULTS.indexOf(r), score: score});
  });

  document.getElementById('quizReset').addEventListener('click', function () {
    form.reset();
    box.hidden = true;
    form.hidden = false;
    window.scrollTo({top: form.getBoundingClientRect().top + window.scrollY - 140, behavior: 'smooth'});
  });
})();
