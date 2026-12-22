"""Pronunciation rules for narration ("vo"), enforced at build time and fixable in place.
    python3 voice_lint.py [--fix] [specs/x.json ...]     # check (or fix) specs; no args = all specs
Rules (agreed with the channel owner):
  1. Every subcontinent player name - first and last - and Indian place names are written in Devanagari.
  2. "U19" / "U-19" / "U 19" is read as "Under nineteen" (the screen may still show U19).
  3. No digits in narration: years and numbers are spelled out in words."""
import os, json, os, re, sys, glob

# Latin -> Devanagari (longest first when applied). Add new names here AND their parts to engine.SHOW (done automatically below).
NAMES = {
    "Maheesh Theekshana": "महीश थीक्षणा", "Theekshana": "थीक्षणा", "Tharindu Ratnayake": "तरिंदु रत्नायके", "Ratnayake": "रत्नायके",
    "Sanath Jayasuriya": "सनथ जयसूर्या", "Jayasuriya": "जयसूर्या", "Sanath": "सनथ",
    "Shaheen Afridi": "शाहीन अफ़रीदी", "Afridi": "अफ़रीदी", "Kamindu Mendis": "कमिंडु मेंडिस", "Kamindu": "कमिंडु", "Adil Rashid": "आदिल राशिद", "Adil": "आदिल",
    "Riyan Parag": "रियान पराग", "Riyan": "रियान", "Parag": "पराग",
    "Mahipal Lomror": "महिपाल लोमरोर", "Mahipal": "महिपाल", "Lomror": "लोमरोर", "Himmat Singh": "हिम्मत सिंह", "Himmat": "हिम्मत", "Jaydev Unadkat": "जयदेव उनादकट", "Unadkat": "उनादकट",
    "Karun Nair": "करुण नायर", "Karun": "करुण",
    "Umesh Yadav": "उमेश यादव", "Umesh": "उमेश", "Satyanarayana Raju": "सत्यनारायण राजू", "Satyanarayana": "सत्यनारायण", "Raju": "राजू", "Prince Yadav": "प्रिंस यादव", "Prince": "प्रिंस", "Digvesh Rathi": "दिग्वेश राठी", "Digvesh": "दिग्वेश", "Rathi": "राठी",
    "Abishek Porel": "अभिषेक पोरेल", "Porel": "पोरेल", "Tejasvi Dahiya": "तेजस्वी दहिया", "Dahiya": "दहिया", "Yash Dhull": "यश ढुल", "Dhull": "ढुल", "Bailapudi Yeswanth": "बैलापुडी येश्वंत", "Yeswanth": "येश्वंत",
    "Tushar Deshpande": "तुषार देशपांडे", "Deshpande": "देशपांडे", "AM Ghazanfar": "ग़ज़नफ़र", "Ghazanfar": "ग़ज़नफ़र", "Shardul Thakur": "शार्दुल ठाकुर", "Shardul": "शार्दुल",
    "Shahbaz Ahmed": "शाहबाज़ अहमद", "Shahbaz": "शाहबाज़", "Shashank Singh": "शशांक सिंह", "Shashank": "शशांक", "Preity Zinta": "प्रीति ज़िंटा", "Preity": "प्रीति", "Mallika Sagar": "मल्लिका सागर", "Mallika": "मल्लिका",
    "Harsha Bhogle": "हर्षा भोगले", "Bhogle": "भोगले", "Harsha": "हर्षा", "Hyderabad": "हैदराबाद", "Osmania": "ओस्मानिया", "Ahmedabad": "अहमदाबाद",
    "Mahendra Singh Dhoni": "महेंद्र सिंह धोनी", "Dhoni": "धोनी", "Mahendra": "महेंद्र", "Singh": "सिंह", "Sourav Ganguly": "सौरव गांगुली", "Ganguly": "गांगुली", "Sourav": "सौरव", "Ravi Shastri": "रवि शास्त्री", "Shastri": "शास्त्री", "Ravi": "रवि", "Anil Kumble": "अनिल कुंबले", "Kumble": "कुंबले", "Anil": "अनिल",
    "Dhruv Jurel": "ध्रुव जुरेल", "Jurel": "जुरेल", "Dhruv": "ध्रुव",
    "Haris Rauf": "हारिस रऊफ", "Rauf": "रऊफ", "Haris": "हारिस", "Mohammad Nawaz": "मोहम्मद नवाज़", "Nawaz": "नवाज़",
    "Praful Hinge": "प्रफुल्ल हिंगे", "Hinge": "हिंगे", "Ibrar Ahmad": "इब्रार अहमद", "Ibrar": "इब्रार", "Basil Hameed": "बासिल हमीद", "Basil": "बासिल", "Hameed": "हमीद", "Saim Ayub": "साइम अयूब", "Saim": "साइम", "Ayub": "अयूब",
    "T Natarajan": "टी नटराजन", "Natarajan": "नटराजन", "Zeeshan Ansari": "ज़ीशान अंसारी", "Zeeshan": "ज़ीशान", "Ansari": "अंसारी", "Khaleel Ahmed": "ख़लील अहमद", "Khaleel": "ख़लील",
    "Harshal Patel": "हर्षल पटेल", "Harshal": "हर्षल", "M Siddharth": "एम सिद्धार्थ", "Siddharth": "सिद्धार्थ",
    "Kusal Mendis": "कुसल मेंडिस", "Kusal": "कुसल", "Mendis": "मेंडिस", "Pavan Rathnayake": "पवन रत्नायके", "Pavan": "पवन", "Rathnayake": "रत्नायके",
    "Nitish Kumar Reddy": "नितीश कुमार रेड्डी", "Nitish": "नितीश", "Reddy": "रेड्डी", "Avishka Fernando": "अविष्का फ़र्नांडो", "Avishka": "अविष्का", "Dushmantha Chameera": "दुष्मंथा चमीरा", "Chameera": "चमीरा",
    "Dunith Wellalage": "दुनिथ वेल्लालगे", "Wellalage": "वेल्लालगे", "Janith Liyanage": "जनिथ लियानगे", "Liyanage": "लियानगे", "Dasun Shanaka": "दासुन शनाका", "Shanaka": "शनाका",
    "Asitha Fernando": "असिथा फ़र्नांडो", "Asitha": "असिथा", "Fernando": "फ़र्नांडो", "Visakhapatnam": "विशाखापत्तनम",
    "Virat Kohli": "विराट कोहली", "Kohli": "कोहली", "Virat": "विराट", "Rohit Sharma": "रोहित शर्मा", "Rohit": "रोहित",
    "Abhishek Sharma": "अभिषेक शर्मा", "Abhishek": "अभिषेक", "Jasprit Bumrah": "जसप्रीत बुमराह", "Jasprit": "जसप्रीत", "Bumrah": "बुमराह",
    "Sachin Tendulkar": "सचिन तेंदुलकर", "Sachin": "सचिन", "Tendulkar": "तेंदुलकर", "MS Dhoni": "एम एस धोनी", "Dhoni": "धोनी",
    "Rishabh Pant": "रिषभ पंत", "Rishabh": "रिषभ", "Pant": "पंत", "Shubman Gill": "शुभमन गिल", "Shubman": "शुभमन", "Gill": "गिल",
    "Sai Sudharsan": "साई सुदर्शन", "Sudharsan": "सुदर्शन", "Ishan Kishan": "इशान किशन", "Ishan": "इशान", "Kishan": "किशन",
    "KL Rahul": "के एल राहुल", "Rahul Tripathi": "राहुल त्रिपाठी", "Tripathi": "त्रिपाठी", "Rahul Dravid": "राहुल द्रविड़", "Dravid": "द्रविड़",
    "Sanju Samson": "संजू सैमसन", "Sanju": "संजू", "Samson": "सैमसन", "Vaibhav Sooryavanshi": "वैभव सूर्यवंशी", "Vaibhav Suryavanshi": "वैभव सूर्यवंशी",
    "Sooryavanshi": "सूर्यवंशी", "Suryavanshi": "सूर्यवंशी", "Vaibhav": "वैभव", "Bhuvneshwar Kumar": "भुवनेश्वर कुमार", "Bhuvneshwar": "भुवनेश्वर",
    "Mohsin Khan": "मोहसिन ख़ान", "Mohsin": "मोहसिन", "Rashid Khan": "राशिद ख़ान", "Rashid": "राशिद", "Yash Dayal": "यश दयाल", "Dayal": "दयाल",
    "Kartik Sharma": "कार्तिक शर्मा", "Kartik": "कार्तिक", "Ruturaj Gaikwad": "ऋतुराज गायकवाड़", "Gaikwad": "गायकवाड़", "Ruturaj": "ऋतुराज", "Naman Dhir": "नमन धीर", "Dhir": "धीर", "Naman": "नमन",
    "Auqib Nabi": "आक़िब नबी", "Nabi": "नबी", "Auqib": "आक़िब", "Yash Thakur": "यश ठाकुर", "Thakur": "ठाकुर", "Yash": "यश", "Anshul": "अंशुल",
    "Anshul Kamboj": "अंशुल कंबोज", "Kamboj": "कंबोज", "Tilak Varma": "तिलक वर्मा", "Tilak": "तिलक", "Shreyas Iyer": "श्रेयस अय्यर",
    "Shreyas": "श्रेयस", "Iyer": "अय्यर", "Hardik Pandya": "हार्दिक पंड्या", "Hardik": "हार्दिक", "Krunal Pandya": "क्रुणाल पंड्या", "Krunal": "क्रुणाल",
    "Pandya": "पंड्या", "Arshdeep Singh": "अर्शदीप सिंघ", "Arshdeep": "अर्शदीप", "Umran Malik": "उमरान मलिक", "Umran": "उमरान",
    "Shoaib Akhtar": "शोएब अख़्तर", "Shoaib": "शोएब", "Babar Azam": "बाबर आज़म", "Babar": "बाबर", "Joginder Sharma": "जोगिंदर शर्मा", "Joginder": "जोगिंदर",
    "Gurnoor Brar": "गुरनूर बराड़", "Gurnoor": "गुरनूर", "Brar": "बराड़", "Aaryavir Sehwag": "आर्यवीर सहवाग", "Aaryavir": "आर्यवीर",
    "Virender Sehwag": "वीरेंद्र सहवाग", "Virender": "वीरेंद्र", "Sehwag": "सहवाग", "Ravindra Jadeja": "रवींद्र जडेजा", "Jadeja": "जडेजा",
    "Kuldeep Yadav": "कुलदीप यादव", "Kuldeep": "कुलदीप", "Mohammed Shami": "मोहम्मद शमी", "Shami": "शमी", "Mohammed Siraj": "मोहम्मद सिराज", "Siraj": "सिराज",
    "Axar Patel": "अक्षर पटेल", "Axar": "अक्षर", "Varun Chakaravarthy": "वरुण चक्रवर्ती", "Varun": "वरुण", "Chakaravarthy": "चक्रवर्ती",
    "Yashasvi Jaiswal": "यशस्वी जायसवाल", "Yashasvi": "यशस्वी", "Jaiswal": "जायसवाल", "Suryakumar Yadav": "सूर्यकुमार यादव", "Suryakumar": "सूर्यकुमार",
    "Prithvi Shaw": "पृथ्वी शॉ", "Prithvi": "पृथ्वी", "Lakshya Raichandani": "लक्ष्य रायचंदानी", "Anvay Dravid": "अन्वय द्रविड़", "Anvay": "अन्वय",
    "Ravichandran Ashwin": "रविचंद्रन अश्विन", "Ashwin": "अश्विन", "Yuzvendra Chahal": "युज़वेंद्र चहल", "Chahal": "चहल", "Prasidh Krishna": "प्रसिद्ध कृष्णा",
    "Avesh Khan": "आवेश ख़ान", "Avesh": "आवेश", "Mayank Agarwal": "मयंक अग्रवाल", "Mayank": "मयंक", "Prabhsimran Singh": "प्रभसिमरन सिंह",
    "Mohammad Rizwan": "मोहम्मद रिज़वान", "Rizwan": "रिज़वान", "Shaheen Shah Afridi": "शाहीन शाह अफ़रीदी", "Shaheen": "शाहीन",
    "Gautam Gambhir": "गौतम गंभीर", "Gambhir": "गंभीर", "Ajinkya Rahane": "अजिंक्य रहाणे", "Rahane": "रहाणे", "Ajaz Patel": "एजाज़ पटेल",
    "Rachin Ravindra": "रचिन रवींद्र", "Rachin": "रचिन", "Ish Sodhi": "ईश सोढ़ी", "Sodhi": "सोढ़ी", "Nitish Rana": "नितीश राणा", "Rahul": "राहुल",
    # Under-19 Asia Cup final, Nov 2026 (India and Pakistan squads)
    "Usman Khan": "उस्मान ख़ान", "Usman": "उस्मान", "Abdul Qadir": "अब्दुल क़ादिर", "Abdul": "अब्दुल", "Qadir": "क़ादिर", "Farhan Yousaf": "फ़रहान यूसुफ़", "Farhan": "फ़रहान", "Yousaf": "यूसुफ़",
    "Hayam Khan": "हयाम ख़ान", "Hayam": "हयाम", "Ahmed Hussain": "अहमद हुसैन", "Ahmed": "अहमद", "Hussain": "हुसैन", "Niqab Shafiq": "निक़ाब शफ़ीक़", "Niqab": "निक़ाब", "Shafiq": "शफ़ीक़",
    "Hamza Zahoor": "हमज़ा ज़हूर", "Hamza": "हमज़ा", "Zahoor": "ज़हूर", "Hasnain Abbas Dar": "हसनैन अब्बास डार", "Hasnain": "हसनैन", "Rizwanullah": "रिज़वानुल्लाह",
    "Mohammad Sayyam": "मोहम्मद सय्यम", "Mohammad": "मोहम्मद", "Sayyam": "सय्यम", "Ali Raza": "अली रज़ा", "Raza": "रज़ा", "Kavya Paresh Patel": "काव्य पारेश पटेल", "Kavya Patel": "काव्य पटेल",
    "Kavya": "काव्य", "Patel": "पटेल", "Mohit Ulva": "मोहित उलवा", "Mohit": "मोहित", "Ulva": "उलवा", "Manal Chauhan": "मानल चौहान", "Manal": "मानल", "Yashbardhan Chauhan": "यशवर्धन चौहान",
    "Yashbardhan": "यशवर्धन", "Chauhan": "चौहान", "VK Vineeth": "वी के विनीत", "Vineeth": "विनीत", "Arjun Rajput": "अर्जुन राजपूत", "Arjun": "अर्जुन", "Rajput": "राजपूत",
    "Aryan Savsani": "आर्यन सावसानी", "Aryan": "आर्यन", "Savsani": "सावसानी", "Chigurupati Venkata": "चिगुरुपति वेंकट", "Chigurupati": "चिगुरुपति", "Venkata": "वेंकट",
    "Lakshya": "लक्ष्य", "Raichandani": "रायचंदानी",
    "Siddharth Joon": "सिद्धार्थ जून", "Joon": "जून", "Siddhant": "सिद्धांत", "Prashanth Veer": "प्रशांत वीर", "Uday Saharan": "उदय सहारन", "Saharan": "सहारन", "Matheesha Pathirana": "मथीशा पथिराना", "Pathirana": "पथिराना", "Wanindu Hasaranga": "वानिन्दु हसरंगा", "Hasaranga": "हसरंगा", "Deepak Chahar": "दीपक चाहर", "Chahar": "चाहर",
    "Washington Sundar": "वॉशिंगटन सुंदर", "Sundar": "सुंदर", "Akash Deep": "आकाश दीप",
    "Devdutt Padikkal": "देवदत्त पडिक्कल", "Padikkal": "पडिक्कल", "Prasidh": "प्रसिद्ध", "Akash": "आकाश", "Ravindra": "रवींद्र",
    "Shahrukh Khan": "शाहरुख़ खान", "Shahrukh": "शाहरुख़", "Rana": "राणा", "Pathum Nissanka": "पथुम निसंका", "Nissanka": "निसंका", "Goa": "गोवा",
    # places
    "Hyderabad": "हैदराबाद", "Gujarat": "गुजरात", "Mumbai": "मुंबई", "Delhi": "दिल्ली", "Chennai": "चेन्नई", "Bengaluru": "बेंगलुरु",
    "Bangalore": "बेंगलुरु", "Ranchi": "रांची", "Rajkot": "राजकोट", "Kolkata": "कोलकाता", "Lucknow": "लखनऊ", "Ahmedabad": "अहमदाबाद",
    "Punjab": "पंजाब", "Rajasthan": "राजस्थान", "Mohali": "मोहाली", "Wankhede": "वानखेड़े", "Jaipur": "जयपुर", "Shillong": "शिलॉन्ग",
    "Meghalaya": "मेघालय", "Chandigarh": "चंडीगढ़", "Cooch Behar": "कूच बिहार", "Vinoo Mankad": "विनू मांकड़", "Muscat": "मस्कट",
}
U19 = re.compile(r"\bU[\s-]?(19|nineteen)\b", re.I)
DIGIT = re.compile(r"\d")
KEYS = sorted(NAMES, key=len, reverse=True)
PAT = re.compile(r"(?<![A-Za-zऀ-ॿ])(" + "|".join(re.escape(k) for k in KEYS) + r")(?![A-Za-z])")


T20 = re.compile(r"\bT20(I|Is)?\b")


def fix_text(s):
    s = U19.sub("Under nineteen", s)
    s = T20.sub(lambda m: "T-twenty international" + ("s" if m.group(1) == "Is" else "") if m.group(1) else "T-twenty", s)
    return PAT.sub(lambda m: NAMES[m.group(1)], s)


def problems(s):
    out = []
    if U19.search(s): out.append("U19 (say 'Under nineteen')")
    for m in PAT.finditer(s): out.append(f"Latin name/place '{m.group(1)}' (use {NAMES[m.group(1)]})")
    if DIGIT.search(s): out.append("digits (spell numbers out)")
    return out


def walk(o, fn, key=None):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "vo" and isinstance(v, str): o[k] = fn(v)
            else: walk(v, fn, k)
    elif isinstance(o, list):
        for v in o: walk(v, fn)


def fix_spec(spec):
    walk(spec, fix_text)
    try:                                                 # series naming for output files (publish/series.py)
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "publish")); import series; series.apply_names(spec)
    except Exception: pass
    return spec


SOURCE = re.compile(r"cricbuzz|cricinfo|espn|sportmonks|cricsheet|wisden|sony\s?liv|star sports|hotstar|crichd", re.I)      # owner rule (21 Nov 2026): never name a data/news source in a video's voice-over or on screen; credit sources only in the YouTube description and the spec's sources[]


HEDGE = re.compile(r"in our (records|archive|ball-by-ball|data|database|files)|by our count|according to our (records|data)|our records|our archive", re.I)      # owner rule (29 Nov 2026): no "in our records / archive" hedging in any video
LEGACY = set(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice_lint_legacy.txt")).read().split()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice_lint_legacy.txt")) else set()      # specs built before the rule: not failed, but never add new ones


def _strings(o, key=None):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("img", "yt", "sources"): continue
            yield from _strings(v, k)
    elif isinstance(o, list):
        for v in o: yield from _strings(v, key)
    elif isinstance(o, str): yield o


def check_spec(spec, fmts=("long", "short")):
    errs = []
    for f in fmts:
        for i, p in enumerate(spec.get(f, []) or []):
            for e in problems(p.get("vo", "")): errs.append(f"{f} p{i}: {e}")
            for s in _strings(p):
                m = SOURCE.search(s)
                h = HEDGE.search(s)
                if h and spec.get("slug") not in LEGACY: errs.append(f"{f} p{i}: hedge phrase '{h.group(0)}' (owner rule: state the number plainly, or verify it / leave it out)"); break
                if m: errs.append(f"{f} p{i}: source name '{m.group(0)}' in voice-over or on-screen text (owner rule: credit sources only in the description)"); break
    return errs


def show_map():
    """Devanagari word -> English word, for captions/SRT."""
    m = {}
    for k, v in NAMES.items():
        for lw, dw in zip(k.split(), v.split()):
            m.setdefault(dw, lw)
    m["ख़ान"] = "Khan"; m["एम"] = "M"; m["एस"] = "S"; m["के"] = "K"; m["एल"] = "L"; m["टी"] = "T"
    return m


if __name__ == "__main__":
    fix = "--fix" in sys.argv
    files = [a for a in sys.argv[1:] if a.endswith(".json")] or sorted(glob.glob("specs/*.json"))
    bad = 0
    for f in files:
        sp = json.load(open(f))
        if fix:
            before = json.dumps(sp, ensure_ascii=False); fix_spec(sp)
            if json.dumps(sp, ensure_ascii=False) != before: json.dump(sp, open(f, "w"), ensure_ascii=False, indent=1); print("fixed", f)
        errs = check_spec(sp)
        if errs: bad += 1; print(f"{f}:"); [print("   ", e) for e in errs]
    sys.exit(1 if bad and not fix else 0)
