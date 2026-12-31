"""Patterns for what a job page says: how long, a deadline, a size, a year, a place, a cost. Every match for time and dates was then read or sampled by hand."""
import re
ST='AL|AK|AZ|AR|CA|CO|CT|DE|DC|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY'
SN='Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|West Virginia|Wisconsin|Wyoming'
NUM=r'(?:\d{1,3}(?:\.\d)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|eighteen|twenty|thirty|a single|single)'
DUR=re.compile(r'\b'+NUM+r'(?:[- ]and[- ]a[- ]half)?\s?[-–]?\s?(?:\+|plus)?\s?(?:to\s'+NUM+r'\s?)?(?:calendar |working |business |consecutive |short |full )?(?:day|week|month|year|wk|mo)s?\b',re.I)
DNO=re.compile(r'warrant|guarant|experience|years? old|year-old|years ago|in business|life ?(?:span|time)|years of|for over \d|for more than|every \d|per day|a day|days a week|24 hours|lease|loan|financ|bond|maintenance|annual|anniversary|storm|flood|event|rated|rating|curing?|cure|since|last \d|past \d|next \d|call|respon|estimate|mortgage|age[sd]?\b',re.I)
SCHED=re.compile(r"dead ?line|\bon[- ]time\b|ahead of schedule|on schedule|in time for|just in time|(?:tight|aggressive|short|accelerated|compressed|fast|strict|demanding|quick|rapid)[- ](?:\w+[- ])?(?:schedule|timeline|time ?frame|deadline|turn ?around)|fast[- ]track|before (?:the )?(?:school|opening|season|holidays?|winter|start of|grand opening|thanksgiving|christmas|summer|new year)|had to (?:be )?(?:opened?|finish(?:ed)?|completed?|done|ready)|needed (?:it |to be |to )(?:open|finish(?:ed)?|completed?|done|ready)|opening day|completion date|under a tight",re.I)
SIZE=re.compile(r"\b\d[\d,.]*\s?\+?\s?(?:k )?(?:sq\.?\s?-?\s?(?:ft|feet|foot|yds?)|square[- ]?(?:feet|foot|footage|yards?)|s\.?f\.?\b|gsf\b|acres?\b|linear (?:feet|foot)|l\.?f\.?\b|units?\b|stor(?:y|ies)\b|beds?\b|miles?\b|tons?\b|cubic yards?|(?:kw|mw|kva|mgd|gpd)\b|keys?\b|rooms?\b|parking (?:spaces|stalls))|\b(?:two|three|four|five|six|seven|eight|ten|twelve)[- ]stor(?:y|ies)\b|\bsize\s*[:\n]\s*\d",re.I)
YEAR=re.compile(r"(?:complet|finish|built|date|year|construct|began|start|open|install|deliver|project)[^\n]{0,40}\b(?:19[5-9]\d|20[012]\d)\b|\b(?:19[5-9]\d|20[012]\d)\b[^\n]{0,20}(?:complet|project|renovat|build|construct)|(?:date|year|completed|completion)[^\n]{0,20}\n\s*(?:\w+ )?(?:\d{1,2},? )?(?:19[5-9]\d|20[012]\d)|(?:^|\n)\s*(?:19[5-9]\d|20[012]\d)\s*(?:$|\n)|\d{1,2}/\d{1,2}/(?:\d\d|\d{4})",re.I)
PLACE=re.compile(r"\b[A-Z][A-Za-z.'’\-]+(?: [A-Z][A-Za-z.'’\-]+){0,3},?\s(?:"+ST+r")\b(?!\.)|\b(?:"+SN+r")\b|\blocation\s*[:\n]",0)
HARD=re.compile(r"challeng|difficult|tight (?:site|space|access|quarters|urban)|(?:remain|stay|kept|keeping)\w*[^.\n]{0,30}\b(?:open|operational|occupied|running)|while (?:the|it)[^.\n]{0,40}(?:open|operat|occupied|in use)|occupied|unforeseen|constrain|limited access|(?:over|at)[- ]?night|night (?:work|shift)|weekend|phas(?:ed|es|ing)|without (?:disrupt|interrupt)|minimi[sz]\w+ (?:disrupt|down)|steep|complex|obstacle",re.I)
COST=re.compile(r"\$\s?\d[\d,.]*\s?(?:million|mil|m|k|b)?\b",re.I)
def dur(t):
    out=[]
    for m in DUR.finditer(t):
        c=t[max(0,m.start()-60):m.end()+45]
        if not DNO.search(c): out.append((m.group(0),re.sub(r'\s+',' ',c)))
    return out
