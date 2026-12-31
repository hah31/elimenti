"""The house: one drawing in 16 pieces, in the order a builder would put them up.

The study's chart draws sixteen of them, each as finished as the share of websites that answer that
question. The test on /custom-home-builder-websites/ adds one piece for every question a site answers.
Colors come from .house in assets/css/style.css.
"""
W, H = 176, 132


def studs(x0, x1, y0, y1, gap):
    out, x = [], x0
    while x <= x1 + 0.01:
        out.append(f'M{x:g} {y0(x) if callable(y0) else y0:g}V{y1:g}')
        x += gap
    return ''.join(out)


# The outline of the finished house, drawn dashed like a plan.
PLAN = ('<path class="house__plan" d="M4 118H172M40 118V66H112V118M32 70L76 28L120 70M92 43V26H101V51M112 84H152V118M106 86L132 62L158 86'
        'M52 118V92H64V118M76 90H100V106H76zM70 56H82V68H70zM120 96H144V118"/>')

PIECES = [
    # 1-2 footings, 3 slab
    '<path class="house__stone" d="M36 118H116V124H36z"/>',
    '<path class="house__stone" d="M116 118H156V124H116z"/>',
    '<path class="house__stone" d="M38 113H154V118H38z"/>',
    # 4-6 framing
    f'<path class="house__stud" d="{studs(41, 74, 66, 113, 6.6)}M40 66H76M40 113H76"/>',
    f'<path class="house__stud" d="{studs(78, 111, 66, 113, 6.6)}M76 66H112M76 113H112"/>',
    f'<path class="house__stud" d="{studs(114, 151, 84, 113, 6.2)}M112 84H152M112 113H152"/>',
    # 7-8 rafters
    '<path class="house__stud" d="M36 66L76 28L116 66M46 66V57M56 66V47.500M66 66V38M76 66V28M86 66V38M96 66V47.500M106 66V57"/>',
    '<path class="house__stud" d="M109 84L132 63L155 84M118 84V76M125 84V69.500M132 84V63M139 84V69.500M146 84V76"/>',
    # 9-10 walls
    '<path class="house__wall" d="M40 113V65L76 31L112 65V113z"/>',
    '<path class="house__wall house__wall--wing" d="M112 113V83L132 65L152 83V113z"/>',
    # 11-12 roofs, 13 chimney
    '<path class="house__roof" d="M30 72L76 28L122 72L117 77L76 38L35 77z"/>',
    '<path class="house__roof" d="M104 88L132 62L160 88L155.500 92L132 70.500L108.500 92z"/>',
    '<path class="house__stone" d="M91.500 25.500H101.500V51L91.500 41.500z"/>',
    # 14 windows, 15 doors
    '<path class="house__glass" d="M76 90H100V106H76zM70 54H82V66H70z"/><path class="house__line" d="M88 90V106M76 98H100M76 54V66M70 60H82"/>',
    '<path class="house__door" d="M52 113V90H64V113z"/><path class="house__door house__door--wide" d="M120 113V95H144V113z"/><path class="house__line" d="M120 101H144M120 107H144"/>',
    # 16 somebody lives here
    '<path class="house__lit" d="M76 90H88V98H76zM88 98H100V106H88zM70 54H76V60H70zM76 60H82V66H76z"/>'
    '<path class="house__smoke" d="M96.500 22C93 17 101 15 97.500 9"/><path class="house__stud" d="M18 118V98"/><path class="house__tree" d="M18 74C9 80 6 92 11 100C15 104 21 104 25 100C30 92 27 80 18 74z"/>',
]
STAGES = [(0, 'An empty lot'), (1, 'Footings and slab'), (4, 'Framing'), (7, 'Rafters up'), (9, 'Walls up'), (11, 'Roof on'), (14, 'Trim and paint'), (16, 'Somebody lives here')]


def clean(s):
    return s.replace('.500', '.5')


def sprite():
    """Every piece once, as symbols the drawings reuse."""
    sym = [f'<symbol id="house-0" viewBox="0 0 {W} {H}">{PLAN}</symbol>'] + [f'<symbol id="house-{i}" viewBox="0 0 {W} {H}">{clean(p)}</symbol>' for i, p in enumerate(PIECES, 1)]
    return '<svg class="house-sprite" width="0" height="0" aria-hidden="true" focusable="false">' + ''.join(sym) + '</svg>'


def pieces_for(pct):
    return int(pct * 16 / 100 + 0.5)


def house(n, cls='house', numbered=False):
    """A house with its first n pieces up. numbered: all 16 pieces, each with data-piece, for the test."""
    use = ''.join(f'<use href="#house-{i}"' + (f' data-piece="{i}"' if numbered else '') + '/>' for i in range(1, (16 if numbered else n) + 1))
    return f'<svg class="{cls}" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false"><use href="#house-0"/>{use}</svg>'


def stage(n):
    return [name for at, name in STAGES if n >= at][-1]
