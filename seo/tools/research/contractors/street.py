"""The street: one drawn building per job. Solid buildings are on the website, dashed ones aren't.

Writes the drawing between its comments on the service page. study_page.py uses the same block, and street_png.js
makes a PNG for anyone who wants to reprint it. The counts are the medians for the 135 contractors whose
newest job online is over two years old and whose city publishes its permits (seo/data/contractor-websites-2026-summary.json).

    python3 seo/tools/research/contractors/street.py            # the page
    node seo/tools/research/contractors/street_png.js           # the PNG
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..'))
PAGES = ['construction-company-websites/index.html']
DATA = json.load(open(os.path.join(ROOT, 'seo/data/contractor-websites-2026-summary.json')))

# Width, path. The ground is y = 0 and up is negative.
SHAPES = {
    'house': (46, 'M4 0V-24L23 -42L42 -24V0ZM0 -20L23 -42L46 -20M18 0V-14H28V0M9 -18H15V-11H9ZM31 -18H37V-11H31ZM32 -33V-41H37V-28'),
    'shop': (50, 'M2 0V-30H48V0ZM2 -30L6 -37H44L48 -30M2 -30V-25Q4.9 -22 7.75 -25Q10.6 -22 13.5 -25Q16.4 -22 19.25 -25Q22.1 -22 25 -25Q27.9 -22 30.75 -25Q33.6 -22 36.5 -25Q39.4 -22 42.25 -25Q45.1 -22 48 -25V-30M7 -4V-18H27V-4ZM33 0V-18H42V0'),
    'office': (44, 'M3 0V-58H41V0ZM0 0H44M9 -51H15V-45H9ZM19 -51H25V-45H19ZM29 -51H35V-45H29ZM9 -39H15V-33H9ZM19 -39H25V-33H19ZM29 -39H35V-33H29ZM9 -27H15V-21H9ZM19 -27H25V-21H19ZM29 -27H35V-21H29ZM16 0V-13H28V0M22 0V-13'),
    'tower': (32, 'M4 0V-78H28V0ZM10 -78V-86H22V-78M16 -86V-94M9 -71H23M9 -64H23M9 -57H23M9 -50H23M9 -43H23M9 -36H23M9 -29H23M9 -22H23M12 0V-14H20V0'),
    'warehouse': (70, 'M2 0V-24L13 -33V-24L24 -33V-24L35 -33V-24H68V0ZM8 0V-13H24V0M8 -4.3H24M8 -8.6H24M42 -17H47V-12H42ZM52 -17H57V-12H52ZM60 0V-12H65V0'),
    'dealer': (74, 'M2 0V-26H72V0ZM0 -26H74V-31H0ZM8 -31V-38H30V-31M8 0V-20H50V0M22 0V-20M36 0V-20M8 -10H50M57 0V-16H66V0'),
    'flat': (52, 'M3 0V-46H49V0ZM1 -46H51V-50H1ZM9 -40H16V-32H9ZM22.5 -40H29.5V-32H22.5ZM36 -40H43V-32H36ZM9 -26H16V-18H9ZM36 -26H43V-18H36ZM9 -12H16V-4H9ZM36 -12H43V-4H36ZM21 0V-15H31V0M21 -18H31V-24H21Z'),
    'school': (78, 'M2 0V-24H76V0ZM28 -24V-36H50V-24M25 -36L39 -46L53 -36ZM39 -46V-56H47V-51H39M8 -17H15V-9H8ZM18 -17H25V-9H18ZM53 -17H60V-9H53ZM63 -17H70V-9H63ZM33 0V-14H45V0M39 0V-14M36 -31H42V-27H36Z'),
}
ON = 'shop house office flat warehouse house shop tower dealer office school house shop flat office house'.split()
OFF = 'office warehouse shop tower house dealer shop flat school'.split()
GAP = 7


def sprite():
    return ('<svg class="street-sprite" width="0" height="0" aria-hidden="true" focusable="false"><defs>'
            + ''.join(f'<path id="b-{k}" d="{d}"/>' for k, (w, d) in SHAPES.items()) + '</defs></svg>')


def row(kinds, cls):
    x, out = 3, []
    for k in kinds:
        out.append(f'<use href="#b-{k}" x="{x}"/>')
        x += SHAPES[k][0] + GAP
    w = x - GAP + 3
    return w, f'<svg class="street-pic__row {cls}" viewBox="0 -97 {w} 99" style="--w:{w}" aria-hidden="true" focusable="false"><path class="street-pic__ground" d="M0 0H{w}"/>{"".join(out)}</svg>'


def block():
    n, since = DATA['permits']['stale']['median_jobs_on_site'], DATA['permits']['stale']['median_addresses_since']
    assert (n, since) == (len(ON), len(OFF)), 'the drawing and the data disagree'
    a, b = row(ON, 'is-in'), row(OFF, '')
    return f'''{sprite()}
        <figure class="street-pic" role="group" aria-label="{n} buildings drawn solid, then {since} drawn as dashed outlines">
            <div class="street-pic__half" style="--w:{a[0]}">{a[1]}<p><strong>{n} jobs</strong> on the website</p></div>
            <div class="street-pic__half" style="--w:{b[0]}">{b[1]}<p><strong>{since} more addresses</strong> with a permit since</p></div>
        </figure>'''


def main():
    for f in PAGES:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        t, n = re.subn(r'(<!-- street: written by [^>]*-->).*?(<!-- /street -->)', lambda m: m.group(1) + '\n        ' + block() + '\n        ' + m.group(2), s, flags=re.S)
        if n != 1:
            sys.exit(f'{f}: no street comments')
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            print('wrote', f)


if __name__ == '__main__':
    main()
