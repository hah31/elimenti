(function () {
    'use strict';

    /* ---------- Scroll fade-in ----------
     * Progressive enhancement: the hiding class is only added here, so with
     * JavaScript off every element stays visible. Elements already on screen
     * at load are never hidden, so the hero and H1 paint immediately.
     */

    var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    if (!reduceMotion && 'requestAnimationFrame' in window) {
        var pending = [];
        var offset = 60;

        document.querySelectorAll('[data-reveal] > *').forEach(function (el) {
            if (el.getBoundingClientRect().top > window.innerHeight) {
                el.classList.add('fade-in');
                pending.push(el);
            }
        });

        // Reveal every element whose top has come within the viewport,
        // including ones skipped past by an anchor jump or a fast scroll.
        var check = function () {
            var limit = window.innerHeight - offset;
            pending = pending.filter(function (el) {
                if (el.getBoundingClientRect().top < limit) {
                    el.classList.add('visible');
                    return false;
                }
                return true;
            });
            if (!pending.length) {
                window.removeEventListener('scroll', onScroll);
                window.removeEventListener('resize', onScroll);
            }
        };

        var ticking = false;
        var onScroll = function () {
            if (ticking) return;
            ticking = true;
            requestAnimationFrame(function () { ticking = false; check(); });
        };

        if (pending.length) {
            window.addEventListener('scroll', onScroll, { passive: true });
            window.addEventListener('resize', onScroll, { passive: true });
        }
    }

    /* ---------- Contact form ----------
     * The submit event only fires once the browser's own checks pass, so disabling
     * the button here stops a second click from sending the inquiry twice. If the
     * visitor comes back with the Back button, the page can be restored from cache
     * with the button still disabled, so pageshow resets it.
     */

    document.querySelectorAll('form.form').forEach(function (form) {
        var button = form.querySelector('button[type="submit"]');
        if (!button) return;
        var label = button.textContent;
        form.addEventListener('submit', function () {
            button.disabled = true;
            button.textContent = 'Sending…';
        });
        window.addEventListener('pageshow', function () {
            button.disabled = false;
            button.textContent = label;
        });
    });

    /* ---------- A job list carried over from /construction-company-websites/ ----------
     * "Send it to us" on the job finder leaves the list in this tab. The visitor sees it
     * in the message box and can change it. It's gone once the form is sent.
     */

    var message = location.pathname === '/contact/' && document.getElementById('f-message');
    if (message && !message.value) {
        try {
            message.value = sessionStorage.getItem('elimenti-list') || '';
            if (message.value) message.rows = 14;
            message.form.addEventListener('submit', function () { sessionStorage.removeItem('elimenti-list'); });
        } catch (e) { /* storage is off, so the box starts empty as usual */ }
    }

    /* ---------- Step-by-step example ----------
     * The steps are a list of pictures in the HTML. This shows one at a time in the
     * same spot, so each change is easy to see. Arrow keys move between steps.
     */

    document.querySelectorAll('.makeover__steps').forEach(function (list) {
        var steps = Array.prototype.slice.call(list.children);
        var bar = document.createElement('div');
        bar.className = 'makeover__bar';
        bar.setAttribute('role', 'tablist');
        bar.setAttribute('aria-label', list.getAttribute('aria-label') || 'Steps');
        list.removeAttribute('aria-label');
        list.setAttribute('role', 'presentation');
        var tabs = steps.map(function (step, i) {
            var tab = document.createElement('button');
            tab.type = 'button';
            tab.className = 'makeover__tab';
            tab.id = 'makeover-tab-' + i;
            tab.textContent = step.getAttribute('data-tab');
            tab.setAttribute('role', 'tab');
            tab.setAttribute('aria-controls', 'makeover-step-' + i);
            step.id = 'makeover-step-' + i;
            step.setAttribute('role', 'tabpanel');
            step.setAttribute('aria-labelledby', tab.id);
            tab.addEventListener('click', function () { show(i); });
            bar.appendChild(tab);
            return tab;
        });
        var show = function (n, focus) {
            steps.forEach(function (step, i) {
                step.hidden = i !== n;
                tabs[i].setAttribute('aria-selected', i === n ? 'true' : 'false');
                tabs[i].tabIndex = i === n ? 0 : -1;
            });
            // Fetch the next picture now, so the swap doesn't flash.
            var next = steps[n + 1] && steps[n + 1].querySelector('img');
            if (next) next.loading = 'eager';
            if (focus) tabs[n].focus();
        };
        bar.addEventListener('keydown', function (event) {
            var move = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[event.key];
            if (!move) return;
            event.preventDefault();
            var now = tabs.indexOf(document.activeElement);
            show((now + move + tabs.length) % tabs.length, true);
        });
        list.parentNode.insertBefore(bar, list);
        show(0);
    });

    /* ---------- Mobile menu ----------
     * The links live in the HTML. Below 768px the .js class (set in <head>)
     * turns the menu into an overlay that this button opens and closes.
     */

    var toggle = document.querySelector('.nav__toggle');
    var menu = document.getElementById('nav-menu');
    if (!toggle || !menu) return;

    var setOpen = function (open) {
        menu.classList.toggle('is-open', open);
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        document.body.style.overflow = open ? 'hidden' : '';
    };

    toggle.addEventListener('click', function () {
        setOpen(!menu.classList.contains('is-open'));
    });

    menu.querySelectorAll('a').forEach(function (a) {
        a.addEventListener('click', function () { setOpen(false); });
    });

    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && menu.classList.contains('is-open')) {
            setOpen(false);
            toggle.focus();
        }
    });
})();
