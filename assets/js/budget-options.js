/* Budget options for the inquiry forms (homepage and contact page).
 *
 * The HTML keeps only "Not sure yet" in the Rough budget select, so the dollar
 * ranges are not in the page source. The first time a visitor touches the form
 * (focus, mouse, touch, keyboard, typing or an autofill), these ranges are
 * added above "Not sure yet", in the same order, with the same text. Each
 * option's value is its text, as it was in the static markup, so the submitted
 * budget is unchanged.
 *
 * Without JavaScript the select still has "Not sure yet", so the form submits.
 * Nothing is added on page load.
 */
(function () {
    'use strict';

    var select = document.getElementById('f-budget');
    if (!select || !select.form) return;

    var form = select.form;
    var RANGES = [
        'Under $3k',
        '$3k\u2013$5k',
        '$5k\u2013$10k',
        '$10k+'
    ];
    var EVENTS = ['focusin', 'pointerdown', 'touchstart', 'click', 'keydown', 'input', 'change'];

    function addRanges() {
        var anchor = null;
        for (var i = 0; i < select.options.length; i++) {
            if (select.options[i].value === 'Not sure yet') {
                anchor = select.options[i];
                break;
            }
        }
        RANGES.forEach(function (text) {
            var option = document.createElement('option');
            option.textContent = text;
            select.insertBefore(option, anchor);
        });
        EVENTS.forEach(function (name) {
            form.removeEventListener(name, addRanges);
        });
    }

    EVENTS.forEach(function (name) {
        form.addEventListener(name, addRanges, { passive: true });
    });
})();
