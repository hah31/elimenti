/* The punch list and the job card on /construction-company-websites/.
 * Keeps the visitor's ticks in their own browser, copies what's left as a list,
 * copies the blank job card, and prints either one by itself.
 */
(function () {
    'use strict';

    var root = document.documentElement;

    function copyText(text, status, done) {
        var said = function () { status.textContent = done; };
        var byHand = function () {
            var t = document.createElement('textarea');
            t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
            document.body.appendChild(t); t.select();
            try { document.execCommand('copy'); said(); } catch (e) { status.textContent = "Your browser wouldn't let us copy it."; }
            t.remove();
        };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(said, byHand); else byHand();
    }
    function printPart(name) {
        root.classList.add('print-part-' + name);
        window.addEventListener('afterprint', function off() {
            root.classList.remove('print-part-' + name);
            window.removeEventListener('afterprint', off);
        });
        window.print();
    }
    function words(e) { return e.textContent.replace(/\s+/g, ' ').trim(); }

    var card = document.getElementById('job-card');
    if (card) {
        var cardStatus = card.querySelector('[role="status"]');
        card.querySelector('[data-do="copy"]').addEventListener('click', function () {
            var lines = Array.prototype.map.call(card.querySelectorAll('dl > div'), function (d) { return words(d.querySelector('dt')) + ':'; });
            var photos = Array.prototype.map.call(card.querySelectorAll('.jobcard__photos li'), function (li, i) { return (i + 1) + '. ' + words(li); });
            copyText('Job card for the website\n\n' + lines.join('\n') + '\n\nPhotos\n' + photos.join('\n'), cardStatus, 'Copied. Send it to whoever ran the job.');
        });
        card.querySelector('[data-do="print"]').addEventListener('click', function () { printPart('jobcard'); });
    }

    var punch = document.getElementById('punch');
    if (!punch) return;
    var KEY = 'elimenti-punch';
    var ticks = Array.prototype.slice.call(punch.querySelectorAll('input[type="checkbox"]'));
    var status = punch.querySelector('[role="status"]');
    var saved = [];
    try { saved = JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { /* starts empty */ }

    function left() { return ticks.filter(function (t) { return !t.checked; }); }
    function say() {
        var n = left().length;
        status.textContent = n === ticks.length ? '' : n ? n + ' of ' + ticks.length + ' left.' : 'All ' + ticks.length + ' done. Send yourself the final invoice.';
    }
    ticks.forEach(function (t) {
        t.checked = saved.indexOf(t.id) > -1;
        t.addEventListener('change', function () {
            try { localStorage.setItem(KEY, JSON.stringify(ticks.filter(function (x) { return x.checked; }).map(function (x) { return x.id; }))); } catch (e) { /* not kept */ }
            say();
        });
    });
    say();

    punch.querySelector('[data-do="copy"]').addEventListener('click', function () {
        copyText('Website punch list\n\n' + left().map(function (t, i) {
            var li = t.parentNode;
            return (i + 1) + '. ' + words(li.querySelector('label')) + '\n   ' + words(li.querySelector('.punch__fix'));
        }).join('\n'), status, 'Copied. It has the ' + left().length + " you haven't ticked.");
    });
    punch.querySelector('[data-do="print"]').addEventListener('click', function () { printPart('punch'); });
}());
