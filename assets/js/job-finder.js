/* "Check your site and find its missing jobs" on /construction-company-websites/.
 *
 * 1. Asks the visitor's own website for its list of jobs, or failing that its newest photo.
 *    WordPress publishes those dates; other platforms don't, and then the visitor picks a year.
 *    It also spots the made-up jobs that come with a WordPress theme (SAMPLES).
 * 2. Looks the company up in a city's own building permit file and lists every address with a
 *    permit in its name since the website's newest job.
 * 3. Draws one building per address, fills in the ones the visitor picks, and copies them out
 *    as a list with blanks to fill.
 *
 * The visitor's browser asks the website and the city directly. Nothing is sent to or stored
 * by elimenti.com unless the visitor presses "Send it to us", which carries the list to the
 * contact form in sessionStorage.
 *
 * Every file's fields, first year and page were checked on December 31, 2026. If a city renames
 * a column its lookup fails politely and links to the city's own page. seo/tools/research/
 * contractors/finder_check.mjs runs a known contractor through every file; run it before
 * changing PLACES.
 */
(function () {
    'use strict';

    // n: contractor name, a: address, d: date, w: kind of permit, s: description, v: value, r: home or business.
    var PLACES = {
        chicago: { t: 'Chicago', since: 2006, u: 'data.cityofchicago.org/resource/ydr8-5enu', page: 'https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu', multi: 10, a: ['street_number', 'street_direction', 'street_name'], d: 'issue_date', w: 'permit_type', s: 'work_description', v: 'reported_cost' },
        nyc: { t: 'New York City', since: 2018, u: 'data.cityofnewyork.us/resource/rbx6-tga4', page: 'https://data.cityofnewyork.us/Housing-Development/DOB-NOW-Build-Approved-Permits/rbx6-tga4', n: 'applicant_business_name', a: ['house_no', 'street_name'], c: 'borough', d: 'issued_date', w: 'work_type', s: 'job_description', v: 'estimated_job_costs' },
        philadelphia: { t: 'Philadelphia', since: 2007, carto: 1, page: 'https://opendataphilly.org/datasets/licenses-and-inspections-building-and-zoning-permits/' },
        dallas: { t: 'Dallas', since: 2018, u: 'www.dallasopendata.com/resource/e7gq-4sah', page: 'https://www.dallasopendata.com/Services/Building-Permits/e7gq-4sah', n: 'contractor', a: ['street_address'], d: 'issued_date', unsorted: 1, w: 'permit_type', s: 'work_description', v: 'value', r: 'land_use' },
        austin: { t: 'Austin', since: 2000, u: 'data.austintexas.gov/resource/3syk-w9eu', page: 'https://data.austintexas.gov/Building-and-Development/Issued-Construction-Permits/3syk-w9eu', n: 'contractor_company_name', a: ['original_address1'], d: 'issue_date', w: 'permit_type_desc', s: 'description', v: 'total_job_valuation', r: 'permit_class_mapped' },
        miami: { t: 'Miami-Dade County', since: 2020, arc: ['services.arcgis.com/8Pc9XBTAsYuxx9Ny/arcgis/rest/services/miamidade_permit_data/FeatureServer/0'], page: 'https://gis-mdc.opendata.arcgis.com/datasets/building-permits-issued-by-miami-dade-county-2-previous-years-to-present', n: 'ContractorName', a: ['PropertyAddress'], d: 'PermitIssuedDate', w: 'ApplicationTypeDescription', s: 'DetailDescriptionComments', v: 'EstimatedValue', r: 'ResidentialCommercial' },
        orlando: { t: 'Orlando', since: 1991, u: 'data.cityoforlando.net/resource/ryhf-m453', page: 'https://data.cityoforlando.net/Permitting/Permit-Applications/ryhf-m453', n: 'contractor_name', a: ['permit_address'], d: 'issue_permit_date', w: 'application_type', w2: 'worktype', s: 'project_name', v: 'estimated_cost', r: 'plan_review_type' },
        seattle: { t: 'Seattle', since: 2002, sets: ['76t5-zqzr', 'c87v-5hwh', 'c4tj-daue'], u: 'data.seattle.gov/resource/', page: 'https://data.seattle.gov/browse?q=permits', n: 'contractorcompanyname', a: ['originaladdress1'], d: 'issueddate', w: 'permittypemapped', s: 'description', v: 'estprojectcost', r: 'permitclassmapped' },
        denver: { t: 'Denver', since: 2011, arc: ['services1.arcgis.com/zdB7qR0BtYrg0Xpl/arcgis/rest/services/ODC_DEV_COMMERCIALCONSTPERMIT_P/FeatureServer/317', 'services1.arcgis.com/zdB7qR0BtYrg0Xpl/arcgis/rest/services/ODC_DEV_RESIDENTIALCONSTPERMIT_P/FeatureServer/316'], home: [0, 1], page: 'https://opendata-geospatialdenver.hub.arcgis.com/search?q=construction%20permits', n: 'CONTRACTOR_NAME', a: ['ADDRESS'], d: 'DATE_ISSUED', w: 'CLASS', v: 'VALUATION' },
        minneapolis: { t: 'Minneapolis', since: 2017, arc: ['services.arcgis.com/afSMGVsC7QlRK1kZ/arcgis/rest/services/CCS_Permits/FeatureServer/0'], page: 'https://opendata.minneapolismn.gov/datasets/ccs-permits', n: 'applicantName', a: ['Display'], d: 'issueDate', w: 'permitType', s: 'comments', v: 'permit_Value', r: 'occupancyType' },
        nashville: { t: 'Nashville', since: 2024, arc: ['services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Building_Permits_Issued_2/FeatureServer/0'], page: 'https://data.nashville.gov/datasets/building-permits-issued', n: 'Contact', a: ['Address'], d: 'Date_Issued', w: 'Permit_Type_Description', s: 'Purpose', v: 'Const_Cost' },
        raleigh: { t: 'Raleigh', since: 2000, arc: ['services.arcgis.com/v400IkDOw1ad7Yad/arcgis/rest/services/Building_Permits/FeatureServer/0'], page: 'https://data-ral.opendata.arcgis.com/datasets/building-permits', n: 'contractorcompanyname', a: ['originaladdress1'], d: 'issueddate', w: 'workclass', s: 'description', v: 'estprojectcost', r: 'permitclassmapped' },
        sandiego: { t: 'San Diego County', since: 2000, u: 'internal-sandiegocounty.data.socrata.com/resource/red2-qccu', page: 'https://data.sandiegocounty.gov/browse?q=building%20permits', n: 'contractor_name', a: ['street_address'], c: 'city', d: 'issued_date', w: 'record_category', s: 'use', v: 'valuation' },
        cincinnati: { t: 'Cincinnati', since: 2010, u: 'data.cincinnati-oh.gov/resource/uhjb-xac9', page: 'https://data.cincinnati-oh.gov/thriving-neighborhoods/Cincinnati-Building-Permits/uhjb-xac9', n: 'companyname', a: ['originaladdress1'], d: 'issueddate', w: 'description', w2: 'workclassmapped', v: 'estprojectcostdec' },
        kansascity: { t: 'Kansas City', since: 1992, until: 'May 2025', u: 'data.kcmo.org/resource/ntw8-aacc', page: 'https://data.kcmo.org/Development/Permits-CPD-Dataset/ntw8-aacc', n: 'contractorcompanyname', a: ['originaladdress1'], d: 'issueddate', w: 'permittypedesc', s: 'description', v: 'estprojectcost', r: 'permitclass' },
        neworleans: { t: 'New Orleans', since: 2012, u: 'data.nola.gov/resource/72f9-bi28', page: 'https://data.nola.gov/Housing-Land-Use-and-Blight/Permits-BLDS/72f9-bi28', n: 'contractorcompanyname', a: ['originaladdress1'], d: 'issuedate', w: 'permittypedesc', s: 'description', v: 'estprojectcost', r: 'permitclassmapped' },
        batonrouge: { t: 'Baton Rouge', since: 2012, u: 'data.brla.gov/resource/7fq7-8j7r', page: 'https://data.brla.gov/Housing-and-Development/EBR-Building-Permits/7fq7-8j7r', n: 'contractorname', a: ['streetaddress'], d: 'issueddate', w: 'permittype', s: 'projectdescription', v: 'projectvalue', r: 'designation' },
        mesa: { t: 'Mesa, Arizona', since: 2003, u: 'citydata.mesaaz.gov/resource/dzpk-hxfb', page: 'https://citydata.mesaaz.gov/Development-Services/Building-Permits/dzpk-hxfb', n: 'contractor_name', a: ['property_address'], d: 'issued_date', w: 'type_of_work', s: 'description_of_work', v: 'total_valuation', r: 'permit_type' },
        honolulu: { t: 'Honolulu', since: 2005, until: 'June 2025', u: 'data.honolulu.gov/resource/4vab-c87q', page: 'https://data.honolulu.gov/City-Services/Building-Permits-January-1-2005-through-June-30-20/4vab-c87q', n: 'contractor', a: ['address'], d: 'issuedate', w: 'proposeduse', v: 'acceptedvalue', r: 'commercialresidential' },
        detroit: { t: 'Detroit', since: 2019, rows: 125488, arc: ['services2.arcgis.com/qvkbeam7Wirps6zC/arcgis/rest/services/bseed_trades_permits/FeatureServer/0'], page: 'https://data.detroitmi.gov/datasets/trades-permits', n: 'contact_business_name', a: ['address'], d: 'issued_date', w: 'permit_type', s: 'work_description' }
    };

    /* ---------- Asking a city ---------- */

    // "ABN Construction Group, LLC" becomes ABN, CONST, GROUP, because permits spell the same firm five ways.
    var DROP = /^(LLC|L|C|INC|INCORPORATED|CO|COMPANY|CORP|CORPORATION|LTD|LIMITED|LP|LLP|PLLC|THE|OF|DBA|AND)$/;
    function tokens(name) {
        var all = String(name || '').toUpperCase().replace(/['\u2019."]/g, '').replace(/[^A-Z0-9]+/g, ' ').trim().split(' ').filter(Boolean);
        var kept = all.filter(function (t) { return !DROP.test(t); });
        return (kept.length ? kept : all).map(function (t) {
            return /^CONST/.test(t) ? 'CONST' : /^(BROS|BROTHERS)$/.test(t) ? 'BRO' : t;
        });
    }

    // Enough of a name to search for, once "The", "Co" and "Inc" are gone?
    function searchable(name) {
        return tokens(name).filter(function (t) { return !DROP.test(t); }).join('').length > 2;
    }

    function query(parts) {
        return '?' + Object.keys(parts).map(function (k) {
            return encodeURIComponent(k) + '=' + encodeURIComponent(parts[k]);
        }).join('&');
    }

    function urls(place, name) {
        var like = '%' + tokens(name).join('%') + '%';
        var fields = function (first) {
            return first.concat(place.a || [], [place.c, place.d, place.w, place.w2, place.s, place.v, place.r]).filter(Boolean).join(',');
        };
        if (place.carto) {
            return ['https://phl.carto.com/api/v2/sql' + query({ q: "SELECT contractorname n, address a, permitissuedate d, permitdescription w, typeofwork w2, approvedscopeofwork s, commercialorresidential r FROM permits WHERE contractorname ILIKE '" + like + "' AND permitissuedate IS NOT NULL ORDER BY permitissuedate DESC LIMIT 3000" })];
        }
        if (place.arc) {
            // Detroit's file has no index on names, and one search of all of it takes about a minute. Its row numbers
            // are indexed, so it's searched in eight pieces at once. The last piece is open-ended, for new rows.
            var pieces = [''];
            if (place.rows) pieces = [0, 1, 2, 3, 4, 5, 6, 7].map(function (i) {
                var step = Math.ceil(place.rows / 8);
                return ' AND ObjectId > ' + step * i + (i < 7 ? ' AND ObjectId <= ' + step * (i + 1) : '');
            });
            return [].concat.apply([], place.arc.map(function (layer) {
                return pieces.map(function (piece) {
                    return 'https://' + layer + '/query' + query({ where: 'UPPER(' + place.n + ") LIKE '" + like + "'" + piece, outFields: fields([place.n]), orderByFields: place.d + ' DESC', resultRecordCount: 2000, returnGeometry: 'false', f: 'json' });
                });
            }));
        }
        var names = [];
        var where = 'upper(' + place.n + ") like '" + like + "'";
        if (place.multi) {
            for (var i = 1; i <= place.multi; i++) names.push('contact_' + i + '_name', 'contact_' + i + '_type');
            where = names.filter(function (f) { return /name$/.test(f); }).map(function (f) { return f + " like '" + like + "'"; }).join(' OR ');
        } else {
            names.push(place.n);
        }
        return (place.sets || ['']).map(function (set) {
            return 'https://' + place.u + set + '.json' + query({ $select: fields(names), $where: where, $order: (place.unsorted ? ':id' : place.d) + ' DESC', $limit: 3000 });
        });
    }

    function isoDate(x) {
        if (x === null || x === undefined || x === '') return '';
        if (typeof x === 'number') return new Date(x).toISOString().slice(0, 10);
        var us = /^(\d\d?)\/(\d\d?)\/(\d\d|\d{4})$/.exec(x);
        if (us) return (us[3].length === 2 ? '20' + us[3] : us[3]) + '-' + ('0' + us[1]).slice(-2) + '-' + ('0' + us[2]).slice(-2);
        return String(x).slice(0, 10);
    }

    // Some files put the contractor's own address after its name.
    function cleanName(n) {
        n = String(n || '').split('\n')[0].split('\\')[0].replace(/["*]/g, '').replace(/\s+/g, ' ').trim();
        var m = /^(.{4,}?)[\s,]+(?:P\.?\s?O\.?\s?BOX|\d{1,6}\s+[A-Z]|SUITE|STE\b)/i.exec(n);
        return (m ? m[1] : n).replace(/[\s,\-]+$/, '').toUpperCase();
    }

    var KEEP = /^(N|S|E|W|NE|NW|SE|SW|II|III|IV|US|FM|IH|SR|LLC|LP|LLP|HVAC|AC)$/;
    function titleCase(s) {
        return String(s || '').trim().split(/\s+/).map(function (w) {
            if (KEEP.test(w.toUpperCase())) return w.toUpperCase();
            return /^\d/.test(w) ? w.toLowerCase() : w.charAt(0).toUpperCase() + w.slice(1).toLowerCase();
        }).join(' ');
    }

    function sentence(s, max) {
        s = String(s || '').replace(/\s+/g, ' ').trim();
        if (s && s === s.toUpperCase()) s = s.toLowerCase();
        s = s.charAt(0).toUpperCase() + s.slice(1);
        return s.length > max ? s.slice(0, max).replace(/\s+\S*$/, '') + '\u2026' : s;
    }

    var HOME = /resid|single[ -]?fam|duplex|dwelling|\bhouse|\btown ?home|condo|two[ -]family|homeowner|^res\b|^r$/i;

    // A few cities file nearly everything as residential, so a big job or a plain word overrules the label.
    function isHome(label, note, value) {
        return HOME.test(label || '') && value < 1500000 && !/office|hospital|school|restaurant|hotel|\bstore\b|retail|warehouse|church|clinic|tenant/i.test(note);
    }

    function rows(place, answer, name, layer) {
        var list = place.carto ? answer.rows : place.arc ? (answer.features || []).map(function (f) { return f.attributes; }) : answer;
        if (!Array.isArray(list)) throw new Error('unexpected answer');
        var want = tokens(name);
        // The city matched letters anywhere ("PLYMESSER" for "Messer"). Here each word has to start a word.
        var hit = function (s) {
            var have = tokens(s);
            var at = -1;
            return want.every(function (t) {
                for (at++; at < have.length; at++) if (have[at].indexOf(t) === 0) return true;
                return false;
            });
        };
        return list.map(function (r) {
            var who = r[place.n];
            var kind = [r[place.w], place.w2 && r[place.w2]];
            var addr = place.a ? place.a.map(function (f) { return r[f]; }).filter(Boolean).join(' ') : r.a;
            if (place.carto) { who = r.n; kind = [r.w, r.w2]; }
            if (place.multi) {
                who = '';
                for (var i = 1; i <= place.multi; i++) {
                    if (hit(r['contact_' + i + '_name']) && /CONTRACTOR/.test(r['contact_' + i + '_type'] || '')) { who = r['contact_' + i + '_name']; break; }
                }
            }
            who = cleanName(who);
            if (!who || !hit(who)) return null;
            kind = kind.filter(Boolean).join(', ').replace(/^PERMIT\s*[-\u2013]\s*/, '');
            return {
                who: who,
                date: isoDate(place.carto ? r.d : r[place.d]),
                addr: titleCase(String(addr || '').split('*')[0].split(' Honolulu /')[0]),
                area: place.c ? titleCase(r[place.c]) : '',
                kind: sentence(kind, 70),
                note: sentence(place.carto ? r.s : place.s && r[place.s], 170),
                value: Math.round(+(place.v && r[place.v]) || 0),
                home: isHome(place.home ? (place.home[layer] ? 'residential' : 'commercial') : place.carto ? r.r : (place.r && r[place.r]) || kind,
                    (place.carto ? r.s : place.s && r[place.s]) || '', +(place.v && r[place.v]) || 0)
            };
        }).filter(function (x) { return x && x.date && x.addr; });
    }

    // One entry per address: a job can have a building, an electrical and a plumbing permit.
    function byAddress(list) {
        var found = {};
        list.forEach(function (x) {
            var key = x.addr.toUpperCase().replace(/[^A-Z0-9]/g, '');
            var j = found[key];
            if (!j) j = found[key] = { addr: x.addr, area: x.area, date: x.date, kinds: [], note: '', value: 0, home: true, permits: 0 };
            j.permits++;
            if (x.date > j.date) j.date = x.date;
            var kind = (x.kind || '').replace(/,\s*(existing|new)$/i, '');
            if (kind && j.kinds.indexOf(kind) < 0) j.kinds.push(kind);
            if (x.note.length > j.note.length) j.note = x.note;
            if (x.value > j.value) j.value = x.value;
            if (!x.home) j.home = false;
        });
        return Object.keys(found).map(function (k) { return found[k]; }).sort(function (a, b) { return a.date < b.date ? 1 : -1; });
    }

    // Homes are shown by the block, not the door.
    function where(j) {
        var a = j.addr;
        if (j.home) {
            a = a.replace(/^(\d+)\S*\s+(?:(?:unit|apt|#)\s*\S+\s+)?/i, function (m, n) {
                return +n < 100 ? '' : Math.floor(+n / 100) * 100 + ' block of ';
            }).replace(/\s+(unit|apt|ste|#).*$/i, '');
        }
        return a + (j.area ? ', ' + j.area : '');
    }

    // Lets finder_check.mjs test this part from the command line.
    if (typeof document === 'undefined') {
        globalThis.jobFinder = { PLACES: PLACES, tokens: tokens, urls: urls, rows: rows, byAddress: byAddress, where: where };
        return;
    }

    /* ---------- Asking a website about its jobs ---------- */

    var JOB_TYPE = /^(projects?|portfolios?|(avada|dt|et|us|cpt|fw|jetpack|astra)[-_]portfolio|portfolio[-_]?(items?|page)|case[-_]?stud(y|ies)|(our|recent|completed|featured)?[-_]?(works?|projects?))$/i;
    var LATIN = /\b(lorem|ipsum|dolor|amet|vestibulum|curabitur|pellentesque|suspendisse|aliquam|vivamus|praesent|quisque|nullam|donec|sagittis|tincidunt|mauris|integer|phasellus|maecenas)\b/i;

    // Jobs that come with WordPress themes, by the date they carry. Each was on three or more unrelated contractors' sites.
    var SAMPLES = {
        '2011-01-16': 'singleportfoliofullscreenslider',
        '2011-12-16': 'singleportfolio23gallery singleportfolio23slider singleportfoliobigslider',
        '2015-01-15': 'cam',
        '2015-02-12': 'clinicalresearchcenter frenchquarterinn guadalupeclinicrenovation thelanghamhotel',
        '2015-02-13': 'chicagohousewithpool danishmodernity dubaihotel greenhouseneighbourhood insiderenovation londonvelodrome magdalencatholicschool manchesterairport newenglandmarina oxforduniversity riverviewgreenbuilding singaporeskyrise stluciasunsets sunriseavenue thecube vilaolmpica westshinjuku',
        '2015-02-15': 'pillpack',
        '2015-06-03': 'walkoutpatio',
        '2015-06-23': 'blueconcretehouse',
        '2015-07-15': 'coffenotebook imacrevolution ipadiphonefreebie macbookairjuice macbookprossd plantplant powerpills sunglasses',
        '2015-07-22': 'bistroterrace gardenpond moderngarden modernpatio townpond woodendecks',
        '2015-07-30': 'mediterrngarden',
        '2015-10-21': 'project1interiordesign project2modernhouse project3hotel project4officetower',
        '2015-10-30': 'project5moreinterior project6livingroomdesign',
        '2015-12-07': 'exclusiveurbanliving floridaheathfacility mainemodernity',
        '2016-04-12': 'leatherdrawstringpouch',
        '2016-05-12': 'aerobics crossfit gymnastics pumpingiron runningspinning weightlifting',
        '2016-09-02': 'bookcover brandingcollection brandingpower creativepitcher mobileappdesign packagedesign',
        '2017-06-17': 'emergencycalls',
        '2017-07-05': 'cablenetworking',
        '2017-08-15': 'electricalinstalljobs',
        '2017-09-15': 'lightingwork',
        '2017-10-15': 'electricalsecurity',
        '2017-11-15': 'energysurveyjob',
        '2018-02-05': 'a4papermockup labeltags papercupsoftdrinks paperpackaging postermockup',
        '2019-08-07': 'creativelogo',
        '2019-10-21': 'svnbranding',
        '2019-10-23': 'ecopackagedesign',
        '2019-11-08': 'branddesign coffee designpack magazine onlinemagazine thesevenwine',
        '2019-12-02': 'postermockup',
        '2019-12-13': 'parkinglotlinestripingproject',
        '2019-12-19': 'asphaltparkinglotreclamation bridgerepairs drivewayrepair highwayproject residentialdriveway sealcoatingmaintenanceproject stateroadresurfacing townshiproads',
        '2020-01-11': 'crasportaligula',
        '2020-03-27': 'commercialmaintenancecontract moderncontemporarykitcheninstallation modernfamilybathroom showerwetroomconstruction',
        '2021-10-12': 'carpentry decorating maintenance plumbing',
        '2022-04-15': 'gravidaarcuactortordignissim scelerisquefermentumduifaucibusin'
    };

    function isSample(job) {
        return LATIN.test(job.t) || (' ' + (SAMPLES[job.d] || '') + ' ').indexOf(' ' + job.t.toLowerCase().replace(/[^a-z0-9]/g, '') + ' ') > -1;
    }

    function ask(url, seconds) {
        var stop = new AbortController();
        var timer = setTimeout(function () { stop.abort(); }, seconds * 1000);
        return fetch(url, { signal: stop.signal, credentials: 'omit' }).then(function (r) {
            if (!r.ok) throw new Error('status ' + r.status);
            return r.json();
        }).finally(function () { clearTimeout(timer); });
    }

    function decode(html) {
        return new DOMParser().parseFromString(html || '', 'text/html').body.textContent.trim();
    }

    function readSite(address) {
        var host = address.trim().replace(/^https?:\/\//i, '').replace(/[\/?#].*$/, '').toLowerCase();
        var other = /^www\./.test(host) ? host.slice(4) : 'www.' + host;
        var read = function (h) {
            var api = 'https://' + h + '/wp-json/wp/v2/';
            var site = { host: host.replace(/^www\./, ''), photo: '', jobs: [] };
            return ask(api + 'media?per_page=1&media_type=image&_fields=date', 15).then(function (m) {
                if (m[0] && m[0].date) site.photo = m[0].date.slice(0, 10);
                return ask(api + 'types', 15);
            }).then(function (types) {
                var bases = Object.keys(types).filter(function (k) { return JOB_TYPE.test(k) && types[k].rest_base; }).map(function (k) { return types[k].rest_base; });
                return Promise.all(bases.map(function (b) {
                    return ask(api + b + '?per_page=100&_fields=date,title', 20).catch(function () { return []; });
                }));
            }).then(function (lists) {
                site.jobs = [].concat.apply([], lists).filter(function (x) { return x.date; }).map(function (x) {
                    return { t: decode(x.title && x.title.rendered), d: x.date.slice(0, 10) };
                });
                return site;
            }).catch(function (e) {
                if (site.photo) return site;
                throw e;
            });
        };
        return read(host).catch(function () { return read(other); }).catch(function () {
            // A site that's there but won't answer us is different from one that isn't there.
            return fetch('https://' + host + '/', { mode: 'no-cors', credentials: 'omit' }).then(function () { return false; }, function () {
                return fetch('https://' + other + '/', { mode: 'no-cors', credentials: 'omit' }).then(function () { return false; }, function () { return true; });
            }).then(function (missing) { return { host: host, photo: '', jobs: [], missing: missing }; });
        });
    }

    /* ---------- The page ---------- */

    var box = document.getElementById('finder');
    if (!box) return;
    var form = box.querySelector('form');
    var out = box.querySelector('.finder__out');
    var siteField = form.querySelector('[name="site"]');
    var nameField = form.querySelector('[name="company"]');
    var placeField = form.querySelector('[name="place"]');
    var button = form.querySelector('button');
    var hint = form.querySelector('.finder__hint');
    var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    var WORDS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'];
    var today = new Date();
    var turn = 0;

    form.hidden = false;

    function el(tag, attrs, kids) {
        var e = document.createElement(tag);
        Object.keys(attrs || {}).forEach(function (k) {
            if (k === 'text') e.textContent = attrs[k];
            else if (k === 'on') e.addEventListener(attrs.on[0], attrs.on[1]);
            else e.setAttribute(k, attrs[k]);
        });
        (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
        return e;
    }
    function month(iso) { var p = iso.split('-'); return MONTHS[p[1] - 1] + ' ' + p[0]; }
    function num(n) { return n < 10 ? WORDS[n] : n.toLocaleString('en-US'); }
    function count(n, one, many) { return num(n) + ' ' + (n === 1 ? one : many); }
    function capital(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
    function ago(iso) {
        var m = Math.floor((today - new Date(iso + 'T12:00:00')) / 2629800000);
        if (m < 1) return 'this month';
        if (m === 1) return 'last month';
        if (m < 24) return num(m) + ' months ago';
        return num(Math.floor(m / 12)) + ' years ago';
    }
    function andList(a) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }

    function shape(j) {
        var t = (j.kinds.join(' ') + ' ' + j.note).toLowerCase();
        if (j.home) return 'house';
        if (j.value > 15e6 || /high-?rise|tower/.test(t)) return 'tower';
        if (/warehouse|industrial|distribution|storage|plant|manufactur/.test(t)) return 'warehouse';
        if (/school|hospital|church|library|clinic|university|college/.test(t)) return 'school';
        if (/restaurant|store|retail|shop|cafe|salon|\bbar\b/.test(t)) return 'shop';
        if (/dealer|showroom|auto|garage/.test(t)) return 'dealer';
        if (/apartment|multi|condo|units/.test(t)) return 'flat';
        return ['office', 'shop', 'flat', 'dealer', 'office'][j.addr.length % 5];
    }
    var WIDE = { house: 46, shop: 50, office: 44, tower: 32, warehouse: 70, dealer: 74, flat: 52, school: 78 };
    function building(j) {
        var k = shape(j);
        var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        svg.setAttribute('viewBox', '-3 -97 ' + (WIDE[k] + 6) + ' 98');
        svg.setAttribute('class', 'street__b');
        svg.style.width = ((WIDE[k] + 6) * 0.62) + 'px';
        var use = document.createElementNS('http://www.w3.org/2000/svg', 'use');
        use.setAttribute('href', '#b-' + k);
        svg.appendChild(use);
        return svg;
    }

    form.addEventListener('submit', function (event) {
        event.preventDefault();
        var place = PLACES[placeField.value];
        var name = nameField.value.trim();
        var site = siteField.value.trim();
        var lookUp = place && searchable(name);
        hint.textContent = '';
        if (!site && !lookUp) {
            hint.textContent = place ? (name ? "That name's too short to search. Type a bit more of it." : "Type your company's name too, the way it's printed on a permit.")
                : name && !placeField.value ? 'Pick where you pull permits too, or type your web address.'
                : 'Type your web address, or your company and where you pull permits.';
            (place ? nameField : name && !placeField.value ? placeField : siteField).focus();
            return;
        }
        var mine = ++turn;
        button.disabled = true;
        out.textContent = '';
        var wait = el('p', { class: 'finder__wait', text: lookUp ? 'Asking ' + place.t + '\u2026' : 'Reading ' + site + '\u2026' });
        out.appendChild(wait);
        var slow = setTimeout(function () { wait.textContent = 'Still asking. Some of these files are big.'; }, 7000);

        var permits = lookUp ? Promise.all(urls(place, name).map(function (u, i) {
            return ask(u, 60).then(function (a) { return rows(place, a, name, i); });
        })).then(function (all) { return [].concat.apply([], all); }).catch(function () { return null; }) : Promise.resolve([]);

        Promise.all([permits, site ? readSite(site) : null]).then(function (r) {
            if (mine !== turn) return;
            out.textContent = '';
            var cut = r[1] ? showSite(r[1]) : '';
            if (lookUp) showPermits(place, name, r[0], cut, r[1]);
            else if (placeField.value) out.appendChild(el('p', {}, ["Your city isn't one of the 20 we can look up. ", el('a', { class: 'text-link', href: '#own-list', text: 'Here\'s how to get the same list' }), '. It takes one email.']));
        }).finally(function () {
            clearTimeout(slow);
            if (mine === turn) button.disabled = false;
        });
    });

    /* Part one: the website. Returns the date of the newest real job, or of the newest photo, or ''. */
    function showSite(site) {
        var fake = site.jobs.filter(isSample);
        var real = site.jobs.filter(function (j) { return !isSample(j); }).sort(function (a, b) { return a.d < b.d ? 1 : -1; });
        var part = el('div', { class: 'finder__site' });
        var line = function (text) { part.appendChild(el('p', { text: text })); };

        if (real.length) {
            var newest = real[0].d;
            var first = real[real.length - 1].d;
            part.appendChild(el('h3', { text: 'The newest job on your website went up ' + ago(newest) }));
            line('It\u2019s \u201c' + real[0].t + '\u201d, from ' + month(newest) + '.' + (real.length > 2 ? ' ' + spread(real, first, newest) : ''));
        } else if (site.photo) {
            part.appendChild(el('h3', { text: 'The newest photo on your website went up ' + ago(site.photo) }));
            line("That was " + month(site.photo) + (fake.length ? '. Your list of jobs has nothing of yours in it.' : ". The site doesn't keep a dated list of jobs, so the photo is the best clue we have."));
        } else if (site.missing) {
            part.appendChild(el('h3', { text: "We couldn't reach " + site.host }));
            line('Check the spelling. If the address is right, the site may be down, and that goes to the top of the list.');
        } else if (!fake.length) {
            part.appendChild(el('h3', { text: site.host + " wouldn't tell us its dates" }));
            line("We can read them on most WordPress sites. Yours isn't on WordPress, or it keeps them to itself. Open your newest job page and see how old it is.");
        }
        if (fake.length) {
            var names = fake.slice(0, 5).map(function (j) { return '\u201c' + j.t + '\u201d'; });
            if (fake.length > 5) names.push(num(fake.length - 5) + ' more');
            part.appendChild(el('p', { class: 'finder__fake' }, [el('strong', { text: capital(count(fake.length, 'job isn\u2019t', 'jobs aren\u2019t')) + ' yours. ' }), andList(names) + ' came with the website\u2019s theme, and ' + (fake.length === 1 ? 'it\u2019s' : 'they\u2019re') + ' live on your site right now. Whoever has the login can delete them in a minute.']));
        }
        out.appendChild(part);
        return real.length ? real[0].d : site.photo;
    }
    function spread(real, first, newest) {
        var days = function (a, b) { return (new Date(b) - new Date(a)) / 864e5; };
        var early = real.filter(function (j) { return days(first, j.d) <= 60; }).length;
        if (real.length > 99) return 'There are at least 100 jobs on the site.';
        if (days(first, newest) <= 60 && days(newest, today) > 365) return 'All ' + num(real.length) + ' of your jobs went up within two months, and nothing\u2019s been added since.';
        if (real.length > 5 && early / real.length >= 0.7 && days(first, today) <= 365) return 'Nearly all ' + num(real.length) + ' of your jobs carry dates from the same few weeks. That usually means the site was moved or rebuilt, so some of them may be older than they look.';
        if (early / real.length >= 0.5 && days(first, newest) > 365) return capital(num(early)) + ' of your ' + num(real.length) + ' jobs went up in the first two months.';
        return 'There are ' + num(real.length) + ' jobs on the site.';
    }

    /* Part two: the permits. */
    function showPermits(place, name, list, siteDate, site) {
        if (!list) {
            out.appendChild(el('p', {}, [place.t + "'s file didn't answer. Try again in a minute, or ", el('a', { class: 'text-link', href: place.page, text: 'search it on their own page' }), '.']));
            return;
        }
        if (!list.length) {
            out.appendChild(el('h3', { text: 'Nothing in ' + place.t + ' under that name' }));
            out.appendChild(el('p', { text: "Try it shorter, the way it's printed on a permit. If you're a general contractor, some of your permits may be under a sub's name, the architect's or the owner's." }));
            return;
        }

        // The same firm turns up under several spellings, and so do strangers with similar names.
        var typed = tokens(name).join(' ');
        var names = {};
        list.forEach(function (x) {
            var key = tokens(x.who).join(' ');
            if (!names[key]) names[key] = { label: x.who, n: 0, on: key.indexOf(typed) === 0 };
            names[key].n++;
        });
        var keys = Object.keys(names).sort(function (a, b) { return names[b].n - names[a].n; });

        var picked = {};
        var recent = (today.getFullYear() - 3) + '-' + ('0' + (today.getMonth() + 1)).slice(-2) + '-01';
        var cut = siteDate || recent;
        var head = el('h3');
        var line = el('p');
        var street = el('div', { class: 'street', 'aria-hidden': 'true' });
        var rowsBox = el('ul', { class: 'finder__jobs' });
        var more = el('button', { type: 'button', class: 'finder__more' });
        var status = el('p', { class: 'finder__status', role: 'status' });
        var limit = 12;

        out.appendChild(head);
        out.appendChild(line);
        if (!siteDate) {
            var pick = el('select', { id: 'finder-cut' });
            pick.appendChild(el('option', { value: recent, text: "I don't know. Use the last three years" }));
            for (var y = today.getFullYear(); y > today.getFullYear() - 9; y--) pick.appendChild(el('option', { value: y + '-12-31', text: 'Sometime in ' + y }));
            pick.appendChild(el('option', { value: '1900-01-01', text: "Never, or there's no website" }));
            pick.addEventListener('change', function () { cut = pick.value; limit = 12; draw(); });
            out.appendChild(el('p', { class: 'finder__cut' }, [el('label', { for: 'finder-cut', text: 'When did the last job go on your website? ' }), pick]));
        }
        if (keys.length > 1) {
            out.appendChild(el('fieldset', { class: 'finder__names' }, [el('legend', { text: 'Which of these are you?' })].concat(keys.slice(0, 10).map(function (k, i) {
                var id = 'finder-who-' + i;
                var tick = el('input', { type: 'checkbox', id: id });
                tick.checked = names[k].on;
                tick.addEventListener('change', function () { names[k].on = tick.checked; draw(); });
                return el('span', {}, [tick, el('label', { for: id, text: titleCase(names[k].label) + ' (' + count(names[k].n, 'permit', 'permits') + ')' })]);
            }))));
        }
        out.appendChild(street);
        var ask3 = el('p', { class: 'finder__ask', text: "Tick the ones you'd show an owner." });
        out.appendChild(ask3);
        out.appendChild(rowsBox);
        out.appendChild(more);
        var tools = el('div', { class: 'finder__tools' }, [
            el('button', { type: 'button', text: 'Copy my list', on: ['click', copy] }),
            el('button', { type: 'button', text: 'Download it', on: ['click', download] }),
            el('button', { type: 'button', text: 'Send it to us', on: ['click', send] })
        ]);
        out.appendChild(tools);
        out.appendChild(status);
        out.appendChild(el('p', { class: 'table-note' }, ['Straight from ', el('a', { class: 'text-link', href: place.page, text: place.t + "'s permit file" }), ', which ' + (place.until ? 'runs from ' + place.since + ' to ' + place.until : 'goes back to ' + place.since) + '. A permit isn\'t always a finished job, and plenty of jobs never needed one, so treat it as a start. Homes show the block, not the house number.']));

        more.addEventListener('click', function () { limit += 24; draw(); });
        draw();

        function current() {
            return byAddress(list.filter(function (x) { return names[tokens(x.who).join(' ')].on; }));
        }
        function sinceCut(all) { return all.filter(function (j) { return j.date > cut; }); }
        function draw() {
            var all = current();
            var since = sinceCut(all);
            var when = siteDate || cut !== recent ? 'since then' : 'in the last three years';
            [street, ask3, rowsBox, tools].forEach(function (e) { e.hidden = !all.length; });
            if (!all.length) {
                head.textContent = 'Is one of these you?';
                line.textContent = 'Nothing in ' + place.t + ' starts with the name you typed, but these come close. Tick yours, or try the name again.';
                rowsBox.textContent = '';
                street.textContent = '';
                more.hidden = true;
                return;
            }
            head.textContent = cut === '1900-01-01' ? capital(count(all.length, 'address', 'addresses')) + ' in all'
                : since.length ? capital(count(since.length, 'address', 'addresses')) + ' ' + when
                : 'Nothing in ' + place.t + ' ' + when;
            line.textContent = place.t + ' has issued permits in this name at ' + count(all.length, 'address', 'addresses') + ' in all.' + (since.length ? '' : ' Here are the newest ones anyway.');
            var shown = since.length ? since : all;

            street.textContent = '';
            shown.slice(0, 40).forEach(function (j) {
                var b = building(j);
                if (picked[j.addr]) b.classList.add('is-in');
                j.b = b;
                street.appendChild(b);
            });
            rowsBox.textContent = '';
            shown.slice(0, limit).forEach(function (j, i) {
                var id = 'finder-job-' + i;
                var tick = el('input', { type: 'checkbox', id: id });
                tick.checked = !!picked[j.addr];
                tick.addEventListener('change', function () {
                    if (tick.checked) picked[j.addr] = j; else delete picked[j.addr];
                    if (j.b) j.b.classList.toggle('is-in', tick.checked);
                    var n = current().filter(function (x) { return picked[x.addr]; }).length;
                    status.textContent = n ? capital(count(n, 'job', 'jobs')) + ' on your list.' : '';
                });
                rowsBox.appendChild(el('li', {}, [tick, el('label', { for: id }, [
                    el('strong', { text: where(j) }),
                    el('span', { text: [month(j.date), j.kinds.slice(0, 2).join(', '), j.value > 999 ? '$' + j.value.toLocaleString('en-US') + ' on the permit' : ''].filter(Boolean).join(' \u00b7 ') }),
                    j.note ? el('span', { text: j.note }) : null
                ])]));
            });
            more.hidden = shown.length <= limit;
            more.textContent = 'Show ' + Math.min(24, shown.length - limit) + ' more of ' + shown.length.toLocaleString('en-US');
        }
        // The ticked ones that still belong to a ticked name, or everything on the list if nothing's ticked.
        function chosen() {
            var all = current();
            var p = all.filter(function (j) { return picked[j.addr]; });
            if (p.length) return p;
            var since = sinceCut(all);
            return since.length ? since : all;
        }
        function forText() { return chosen().slice(0, 40); }
        function howMany() {
            var all = chosen().length, sent = forText().length;
            return sent < all ? 'the newest 40 of ' + all.toLocaleString('en-US') : sent === 1 ? 'one job' : 'all ' + num(sent);
        }
        // With the blanks to fill in for a copy, without them in a message to us.
        function asText(blanks) {
            return 'Jobs to add to our website' + (site ? ' (' + site.host + ')' : '') + '\nFrom ' + place.t + "'s permit file, " + month(today.toISOString().slice(0, 10)) + '\n\n' + forText().map(function (j, i) {
                var kind = j.kinds[0] || '';
                if (kind !== kind.toUpperCase()) kind = kind.toLowerCase();
                return (i + 1) + '. ' + where(j) + '. Permit: ' + month(j.date) + (kind ? ', ' + kind : '') + '.' + (blanks ? '\n   What we call it:\n   What we did:\n   Size:\n   How long it took:\n   The date it had to be ready by:\n   What was hard:\n   Who has the photos:' : '');
            }).join(blanks ? '\n\n' : '\n');
        }
        function copy() {
            var text = asText(true);
            var done = function () { status.textContent = 'Copied ' + howMany() + ', with blanks to fill in. Paste it in an email to whoever has the photos.'; };
            if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fallback); else fallback();
            function fallback() {
                var t = el('textarea', { 'aria-hidden': 'true' });
                t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
                document.body.appendChild(t); t.select();
                try { document.execCommand('copy'); done(); } catch (e) { status.textContent = "Your browser wouldn't let us copy it. Download it instead."; }
                t.remove();
            }
        }
        function download() {
            var q = function (s) { return '"' + String(s).replace(/"/g, '""') + '"'; };
            var csv = [['Address', 'Newest permit', 'Kind of permit', 'What the permit says', 'Value on the permit', 'What we call it', 'What we did', 'Size', 'How long it took', 'The date it had to be ready by', 'What was hard', 'Who has the photos']].concat(chosen().map(function (j) {
                return [where(j), j.date, j.kinds.join(', '), j.note, j.value || '', '', '', '', '', '', '', ''];
            })).map(function (r) { return r.map(q).join(','); }).join('\r\n');
            var a = el('a', { href: URL.createObjectURL(new Blob(['\ufeff' + csv], { type: 'text/csv' })), download: 'jobs-for-our-website.csv' });
            document.body.appendChild(a); a.click(); a.remove();
            status.textContent = 'Downloaded ' + (chosen().length === 1 ? 'one job' : 'all ' + num(chosen().length)) + '. It opens in Excel, with a column for each blank.';
        }
        function send() {
            try { sessionStorage.setItem('elimenti-list', asText(false)); } catch (e) { /* the form still works without it */ }
            location.href = '/contact/';
        }
    }
}());
