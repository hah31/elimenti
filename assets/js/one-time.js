/* Two small helpers for /one-time-wordpress-fixes/.
 *
 * 1. "Tap what applies" buttons above the list box. Each one starts a line,
 *    ready to be finished ("Photos or files to swap:"). Tapping it again takes
 *    the line out, unless somebody has typed on it: then it moves the cursor
 *    there instead of deleting their words. The lines are ordinary text in the
 *    message field; nothing else is saved or sent.
 * 2. A button that copies the message people can send to any provider.
 *
 * Both are hidden in the HTML and shown here, so without JavaScript the form is
 * a plain text box that still sends, and the message is still on the page.
 */
(function () {
    'use strict';

    document.querySelectorAll('.picks').forEach(function (box) {
        var list = document.getElementById(box.getAttribute('data-for'));
        var status = box.querySelector('[role="status"]');
        if (!list || !status) return;

        var buttons = Array.prototype.slice.call(box.querySelectorAll('.pick'));

        var starter = function (button) {
            return '- ' + button.getAttribute('data-line');
        };

        // A button is on while its line is in the box, however the line got there or left.
        var sync = function () {
            buttons.forEach(function (button) {
                button.setAttribute('aria-pressed', String(list.value.indexOf(starter(button)) > -1));
            });
        };

        var write = function (lines, message) {
            list.value = lines.join('\n');
            list.dispatchEvent(new Event('input', { bubbles: true }));
            list.scrollTop = list.scrollHeight;
            status.textContent = message;
        };

        buttons.forEach(function (button) {
            button.addEventListener('click', function () {
                var start = starter(button);
                var lines = list.value ? list.value.split('\n') : [];
                var at = lines.findIndex(function (line) { return line.indexOf(start) === 0; });

                if (at < 0) {
                    while (lines.length && !lines[lines.length - 1].trim()) lines.pop();
                    write(lines.concat(start + ' '), 'Line added to your list.');
                } else if (lines[at].trim() === start) {
                    lines.splice(at, 1);
                    write(lines, 'Line removed from your list.');
                } else {
                    var end = lines.slice(0, at + 1).join('\n').length;
                    list.focus();
                    list.setSelectionRange(end, end);
                }
            });
        });

        list.addEventListener('input', sync);
        sync();
        box.hidden = false;
    });

    document.querySelectorAll('[data-copy]').forEach(function (button) {
        var from = document.getElementById(button.getAttribute('data-copy'));
        var status = button.parentNode.querySelector('[role="status"]');
        if (!from || !status || !navigator.clipboard) return;

        button.addEventListener('click', function () {
            navigator.clipboard.writeText(from.innerText.trim()).then(function () {
                status.textContent = 'Copied.';
            }, function () {
                status.textContent = 'Your browser blocked that. Select the text above instead.';
            });
        });
        button.parentNode.hidden = false;
    });
})();
