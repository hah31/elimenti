"""Second pass on the job lists: placeholders ("Test 1"), sentences of theme filler, and lists that are kinds of work ("Kitchens", "Commercial") and not jobs."""
import re
W=set("""a an and the of for our your with in on to by more all other misc various general new custom full total complete quality professional services service work works job jobs project projects photo photos picture pictures gallery galleries portfolio image images click view see
residential commercial industrial retail hospitality healthcare medical education educational government municipal institutional religious office offices restaurant restaurants hotel hotels school schools church churches warehouse warehouses multi multifamily family single apartment apartments condo condos senior living public private sector buildings building builds build design
kitchen kitchens bath baths bathroom bathrooms bedroom bedrooms living dining room rooms basement basements attic attics garage garages closet closets laundry fireplace fireplaces interior interiors exterior exteriors outdoor outdoors indoor home homes house houses
roof roofs roofing reroofing siding gutter gutters window windows door doors deck decks decking porch porches patio patios pergola pergolas fence fences fencing gate gates railing railings stair stairs staircase staircases addition additions sunroom sunrooms screen enclosure enclosures carport carports cover covers pool pools spa hardscape hardscapes landscape landscaping retaining wall walls walkway walkways driveway driveways
floor floors flooring tile tiles tiling hardwood wood vinyl laminate carpet countertop countertops cabinet cabinets cabinetry millwork carpentry trim molding painting paint staining drywall plaster stucco insulation framing
concrete masonry brick stone stonework block tuckpointing foundation foundations paving asphalt excavation excavating grading demolition site sitework utility utilities sewer septic water drainage waterproofing sealing coating coatings metal steel shingle shingles slate copper flat epdm tpo ornamental chain link
electrical electric lighting lights panel panels generator generators solar plumbing plumber hvac heating cooling air conditioning mechanical ventilation duct ductwork boiler boilers fire sprinkler sprinklers security access control controls system systems
remodel remodels remodeling remodelling renovation renovations restoration restorations repair repairs replacement replacements installation installations install maintenance construction constructions contracting refinishing refinish upgrade upgrades improvement improvements conversion conversions finishing finished cleaning inspection inspections emergency storm damage hail
furnace furnaces repointing sealant sealants caulking additional multi housing pump pumps radiant daycare daycares worship lobbies lobby guestrooms guestroom buffets hospitals hospital clinics clinic resorts resort athletic center centers institution institutions marine facility facilities tenant improvements stores store shopping malls mall bank banks agricultural farm farms heavy civil highway roads road bridges bridge streets street transportation infrastructure aviation airport airports energy power plant plants oil gas refinery refineries automotive dealership dealerships gyms gym fitness recreation parks park community centers clubhouse clubhouses library libraries courthouse government federal state county city military army navy
wiring rewiring switchboard outlets fixtures fixture motors motor ev charger chargers audio video data communications fiber network
before after modern contemporary traditional luxury high end small large structural glass skylight skylights traffic guardrails guardrail parking lots lot meeting space spaces white box testimonials clients client showroom""".split())
PH=re.compile(r'^\s*(?:test|template|sample|demo|example|untitled|title|project title|portfolio (?:item|title|post)|single (?:project|portfolio)|new (?:project|portfolio)|hello world|item|your (?:project|title)|project name|image|post)\b[\s\d#().\-a-z]{0,14}$',re.I)
AUTO=re.compile(r'\b(italian pasta|chicken|beef|steak|punch party|hipster|outfit|corporate identity|minimalist|softy|hive online|phone store|veritatis|molestias|tires?|oil change|transmission|engine diagnostic|brake|yoga|spinning|logo|mockup|t-?shirt|pouch|overdraft|banks? wake|start-?up|photoshoot|typography|branding|web design|app design|crypto|law ?suit|legal advice|coffee cup|wedding shoot)\b',re.I)
def toks(t): return re.findall(r"[a-z]+",t.lower().replace('’',"'").replace("'s",''))
def kind(t):
    if PH.match(t or '') : return 'placeholder'
    a=toks(t); num=bool(re.search(r'\d',t or ''))
    if not a: return 'blank' if not num else 'job'
    if all(w in W for w in a) and not num: return 'type'
    if AUTO.search(t): return 'odd'
    return 'job'
def judge(titles):
    k=[kind(t) for t in titles]; n=len(k); c={x:k.count(x) for x in set(k)}
    if (c.get('placeholder',0))/n>=.6: return 'placeholder'
    if (c.get('type',0)+c.get('blank',0))/n>=.6: return 'types'
    if c.get('odd',0)/n>=.5: return 'odd'
    return 'jobs'
