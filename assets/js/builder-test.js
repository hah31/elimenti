/* The kitchen table test on /custom-home-builder-websites/. Everything it shows is already in the page:
 * without this script the questions, the advice and the sentences still work, there's just no score.
 * Ticks are remembered in this browser only; nothing is sent anywhere.
 */
(function () {
    'use strict';

    var root = document.getElementById('kitchen-table');
    if (!root) return;

    var KEY = 'kitchen-table-test';
    var boxes = Array.prototype.slice.call(root.querySelectorAll('input[type="checkbox"]'));
    var pieces = root.querySelectorAll('[data-piece]');
    var score = root.querySelector('.ktest__score');
    var compare = root.querySelector('.ktest__compare');
    var next = root.querySelector('.ktest__next');
    var below = root.dataset.below.split(',').map(Number);
    var stages = root.dataset.stages.split('|').map(function (s) { return s.split(':'); });
    var total = root.dataset.total;
    var typical = Number(root.dataset.typical);
    var intro = compare.textContent;

    function code(box) { return box.id.replace('tick-', ''); }

    function fillText(id) {
        var copy = document.getElementById(id).cloneNode(true);
        copy.querySelectorAll('.blank').forEach(function (b) { b.textContent = '[' + b.textContent + ']'; });
        return copy.textContent.trim();
    }

    function question(box) {
        return root.querySelector('label[for="' + box.id + '"]').firstChild.textContent.trim();
    }

    function stage(n) {
        return stages.filter(function (s) { return n >= Number(s[0]); }).pop()[1];
    }

    function show(fresh) {
        var n = boxes.filter(function (b) { return b.checked; }).length;
        pieces.forEach(function (p) { p.classList.toggle('is-up', Number(p.dataset.piece) <= n); });
        score.innerHTML = '<strong>' + n + ' of ' + boxes.length + '</strong> <span>' + stage(n) + '</span>';
        if (!n) {
            compare.textContent = fresh ? intro : 'Back to an empty lot. ' + root.dataset.none + ' of the ' + total + ' builders we read are here too.';
        } else if (n === boxes.length) {
            compare.textContent = 'All sixteen. ' + root.dataset.all + ' of the ' + total + ' builders we read got this far.';
        } else if (n < typical) {
            compare.textContent = 'The typical builder\'s site answers ' + typical + '.';
        } else if (n === typical) {
            compare.textContent = 'This is where the typical builder\'s site stops.';
        } else {
            compare.textContent = 'More answers than ' + below[n] + '% of the ' + total + ' builders we read.';
        }
        var missing = boxes.filter(function (b) { return !b.checked; }).sort(function (a, b) { return a.dataset.first - b.dataset.first; });
        next.hidden = !n || !missing.length;
        next.textContent = '';
        if (!next.hidden) {
            next.append(missing.length > 3 ? 'Write these first: ' : 'Still to write: ');
            missing.slice(0, 3).forEach(function (b, i, list) {
                var a = document.createElement('a');
                a.className = 'text-link';
                a.href = '#ask-' + code(b);
                a.textContent = b.dataset.name;
                next.append(i ? (i === list.length - 1 ? ' and ' : ', ') : '', a);
            });
            next.append('.');
        }
    }

    function save() {
        try {
            localStorage.setItem(KEY, boxes.filter(function (b) { return b.checked; }).map(code).join(','));
        } catch (e) { /* private window or storage turned off */ }
    }

    // The message goes in the empty status element next to the button, so it's both seen and read out.
    var timers = new WeakMap();
    function say(status, text) {
        clearTimeout(timers.get(status));
        status.textContent = '';
        requestAnimationFrame(function () { status.textContent = text; });
        timers.set(status, setTimeout(function () { status.textContent = ''; }, 2500));
    }

    function copy(text, status) {
        if (!navigator.clipboard) return say(status, 'Couldn\'t copy. Select the text instead.');
        navigator.clipboard.writeText(text).then(
            function () { say(status, 'Copied'); },
            function () { say(status, 'Couldn\'t copy. Select the text instead.'); }
        );
    }

    root.addEventListener('change', function (event) {
        if (event.target.type !== 'checkbox') return;
        show(false);
        save();
    });

    root.addEventListener('click', function (event) {
        var button = event.target.closest('button');
        var link = event.target.closest('.ktest__next a');
        if (link) {
            document.querySelector(link.getAttribute('href') + ' details').open = true;
            return;
        }
        if (!button) return;
        var status = button.parentNode.querySelector('[role="status"]');
        if (button.dataset.copy) {
            copy(fillText(button.dataset.copy), status);
        } else if (button.dataset.act === 'copy') {
            var missing = boxes.filter(function (b) { return !b.checked; });
            if (!missing.length) return say(status, 'Nothing\'s missing.');
            copy(missing.map(function (b) { return question(b) + '\n' + fillText('fill-' + code(b)); }).join('\n\n'), status);
        } else if (button.dataset.act === 'reset') {
            boxes.forEach(function (b) { b.checked = false; });
            show(true);
            save();
        } else if (button.dataset.act === 'print') {
            window.print();
        }
    });

    // On paper, every answer is open and the rest of the page is left out.
    var opened = [];
    window.addEventListener('beforeprint', function () {
        if (!document.documentElement.classList.contains('print-ktest')) return;
        root.querySelectorAll('details:not([open])').forEach(function (d) { d.open = true; opened.push(d); });
    });
    window.addEventListener('afterprint', function () {
        document.documentElement.classList.remove('print-ktest');
        opened.splice(0).forEach(function (d) { d.open = false; });
    });
    root.querySelector('[data-act="print"]').addEventListener('click', function () {
        document.documentElement.classList.add('print-ktest');
    }, true);

    try {
        var saved = (localStorage.getItem(KEY) || '').split(',');
        boxes.forEach(function (b) { b.checked = saved.indexOf(code(b)) > -1; });
    } catch (e) { /* no storage: start empty */ }
    show(true);
}());
