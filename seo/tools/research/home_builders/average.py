"""The average custom home builder's homepage, drawn from the most common choices in the study."""
from questions import S, share

W = S['words_pct']
P = S['phrases_pct']


def r(x):
    return int(x + 0.5)


NO_PLACE = 100 - S['main_heading']['names_place_pct']
assert S['menu_pct']['Home'] > 50 and min(S['menu_pct'][k] for k in ('Home', 'About', 'Services', 'Gallery', 'Contact')) > max(v for k, v in S['menu_pct'].items() if k not in ('Home', 'About', 'Services', 'Gallery', 'Contact'))
assert max(S['button_pct'], key=S['button_pct'].get) == 'contact' and S['first_screen']['photo_pct'] > 50
assert max(P, key=P.get) == 'build your dream home' and max(S['platforms_pct'], key=S['platforms_pct'].get) == 'WordPress'


def window(pins=True, eager=False):
    pin = (lambda n: f'<b class="pin">{n}</b>') if pins else (lambda n: '')
    load = '' if eager else ' loading="lazy"'
    return f'''<div class="avgsite__win">
                        <div class="avgsite__bar" aria-hidden="true"><i></i><i></i><i></i><span>Home | Last Name Custom Homes</span>{pin(7)}</div>
                        <div class="avgsite__nav">
                            <span class="avgsite__logo">LAST NAME <small>CUSTOM HOMES {pin(1)}</small></span>
                            <span class="avgsite__menu"><span>Home</span> <span>About</span> <span>Services</span> <span>Gallery</span> <span>Contact</span></span>
                        </div>
                        <div class="avgsite__hero">
                            <img src="/assets/img/builders/average-homepage-1280.webp" srcset="/assets/img/builders/average-homepage-640.webp 640w, /assets/img/builders/average-homepage-1280.webp 1280w" sizes="(min-width: 1100px) 1000px, 92vw" width="1280" height="640" alt="A large house at dusk with every light on"{load} decoding="async">
                            {pin(2)}
                            <span class="avgsite__copy"><b>Building Your Dream Home {pin(3)}</b><span>Quality craftsmanship. {pin(4)} Attention to detail. A builder you can trust.</span><em>CONTACT US</em> {pin(6)}</span>
                        </div>
                        <div class="avgsite__body"><b>Welcome to Last Name Custom Homes</b>We bring your vision to life. {pin(5)} From the first sketch to the final walkthrough, our team is with you every step of the way.</div>
                        <div class="avgsite__empty">Nothing about cost, build time or the contract {pin(8)}</div>
                    </div>'''


NOTES = [
    f'<strong>{S["name_pct"]["custom homes"]}%</strong> have “custom homes” in the company name. {S["name_pct"]["homes"]}% have the word homes in it somewhere.',
    f'<strong>{r(S["first_screen"]["photo_pct"])}%</strong> open on one big photo. That’s from {S["first_screen"]["homepages"]} homepages we picked at random and looked at. Another {S["first_screen"]["video_pct"]}% open on a video.',
    f'<strong>{r(W["dream"])}%</strong> use the word dream on the homepage. One in five offers to build your dream home, in almost those words. And {NO_PLACE}% of main headings don’t name a town or a state.',
    f'<strong>{r(W["quality"])}%</strong> say quality, {r(W["craftsmanship"])}% craftsmanship, {r(W["trust"])}% trust and {r(W["attention to detail"])}% attention to detail.',
    f'<strong>{r(P["bring your vision to life"])}%</strong> bring your vision to life. {r(P["every step of the way"])}% are with you every step of the way.',
    f'<strong>{S["button_pct"]["contact"]}%</strong> have a button that says contact, more than any other.',
    f'<strong>{S["platforms_pct"]["WordPress"]:.0f}%</strong> run on WordPress. Wix has {S["platforms_pct"]["Wix"]:.0f}% and Squarespace {S["platforms_pct"]["Squarespace"]:.0f}%.',
    f'<strong>What isn’t there:</strong> what a house costs to build ({100 - share("COST")}% of sites never say), how long one takes ({100 - share("TIMELINE")}%) and whether it’s a fixed price or cost plus ({100 - share("CONTRACT")}%).',
]


def notes():
    return '<ol class="avgsite__notes">\n' + '\n'.join(f'                        <li><b class="pin">{i}</b><span>{t}</span></li>' for i, t in enumerate(NOTES, 1)) + '\n                    </ol>'
