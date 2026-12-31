"""Is this website a contractor's own? Decided from its own title, description, heading and first words, not from the map category alone."""
import re
YES=re.compile(r"contract(?:or|ing)|construct(?:ion|ors?)|\bbuild(?:er|ers|ing|s)\b|remodel|renovat|roof|plumb|hvac|heating|cooling|air condition|furnace|electric(?:al|ian|ians)?\b|concrete|mason(?:ry)?|paint(?:ing|ers?)|drywall|insulat|floor(?:ing|s)|carpent|excavat|grading|paving|asphalt|demolition|siding|gutters?|windows?|cabinet|\btile\b|\bdeck(?:s|ing)?\b|fenc(?:e|ing)|handyman|design[- ]build|waterproof|foundation repair|sewer|drain|septic|steel erect|fire protection|sprinkler|glazing|millwork|framing|restoration|solar|generator|mechanical|kitchen|bath(?:room)?s?\b|home improvement|epoxy|stucco|pool",re.I)
NO=re.compile(r"\b(?:supply|supplies|wholesale|distribut(?:or|ion)|manufactur(?:er|ing|ers)|association|chamber|union|local \d+|city of|county of|department|district|school|college|university|academy|magazine|realt(?:or|y)|real estate|insurance|law firm|attorney|staffing|recruit|software|apps?|directory|marketing|church|museum|hotel|apartments?|storage units|rental|rentals|car wash|auto body|auto repair|collision|salon|dental|clinic|restaurant|trucking|tow(?:ing)|for sale|domain|casino|slot|bet(?:ting)?|poker|lumber|building materials|home center|showroom|museum)\b",re.I)
def head(r): return ' | '.join([r.get('title') or '',r.get('desc') or '',' / '.join(r.get('h1') or [])])
def is_contractor(r):
    if r.get('st')!=200 or (r.get('words') or 0)<60: return False
    h=head(r); t=(r.get('text') or '')[:2500]
    y=len(set(x.lower() for x in YES.findall(h))); yb=len(set(x.lower() for x in YES.findall(t))); n=NO.findall(h)
    if n and y<2: return False
    return y>=1 and yb>=2 or yb>=4 and not n
