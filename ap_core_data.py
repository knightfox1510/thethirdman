"""'What they already have' block for the six auction-preview Shorts (owner, 14 Dec 2026): who is kept, the key trade-ins, and the open leadership question.
Every fact has two press sources (see SRC); no opinion lines. Used by make_<team>_auction.py via block(team)."""
SRC = {
 "kkr": "Cameron Green, Rovman Powell, Narine, Allen and Seifert kept (five overseas) and no captain after Rahane's retirement: Outlook India, Khel Now, MyKhel, WION (Nov-Dec 2026).",
 "gt": "Butler, Banton and Phillips kept; Shahrukh Khan released: Outlook India, Deccan Chronicle (PTI), ANI, Khel Now, MyKhel (17 Nov 2026).",
 "mi": "Arshdeep Singh to Mumbai for Hardik Pandya (to Punjab): MyKhel, Sportsdigest, News24, Asianet (Nov 2026).",
 "srh": "Cummins' IPL 2027 availability not confirmed, Ishan Kishan led in 2026 in his absence: Khel Now, MyKhel, Telangana Today, Deccan Herald, Outlook India; Khaleel Ahmed and Nathan Ellis to Hyderabad: Outlook India, MyKhel, Khel Now, Sunday Guardian.",
 "csk": "Zaheer Khan named head coach (replacing Stephen Fleming): WION, CricTracker, Gulf News, Free Press Journal; Livingstone and Edwards from Hyderabad: Outlook India, MyKhel, Khel Now, Sunday Guardian.",
 "lsg": "Sam Curran to Lucknow for Mohammed Shami and M Siddharth, Pant to Delhi for Kuldeep Yadav, no captain confirmed: Outlook India, MyKhel, Khel Now, Open magazine.",
}
B = {
 "kkr": ("Before the list, what Kolkata already have. Cameron Green, Rovman Powell and Narine are kept, with Allen and Seifert. That is five overseas players. But there is no captain, since Rahane retired.",
         [{"tag": "KEPT", "head": "GREEN · POWELL · NARINE", "sub": ["WITH ALLEN AND SEIFERT", "FIVE OVERSEAS PLAYERS KEPT"]},
          {"tag": "THE GAP", "head": "NO CAPTAIN", "sub": ["RAHANE HAS RETIRED", "A NEW CAPTAIN IS NOT YET NAMED"], "hot": True}]),
 "gt": ("Before the list, what Gujarat already have. Gill, Sudharsan and Butler are kept at the top, with Banton and Phillips as cover. And Shahrukh was released, so buying him again would be a re-sign.",
        [{"tag": "KEPT AT THE TOP", "head": "GILL · SUDHARSAN · BUTLER", "sub": ["THE SAME THREE AS LAST YEAR"]},
         {"tag": "KEPT AS COVER", "head": "BANTON · PHILLIPS", "sub": ["BOTH OVERSEAS PLAYERS"]},
         {"tag": "RELEASED", "head": "SHAHRUKH KHAN", "sub": ["A BID NOW WOULD BE A RE-SIGN"], "hot": True}]),
 "mi": ("Before the list, what Mumbai already have. Arshdeep Singh came in from Punjab, for Hardik Pandya. And Rohit, Surya and Tilak are all kept.",
        [{"tag": "THE TRADE", "head": "ARSHDEEP IN, HARDIK OUT", "sub": ["SWAP WITH PUNJAB", "NOW IN THE SAME ATTACK AS BUMRAH"], "hot": True},
         {"tag": "KEPT", "head": "ROHIT · SURYA · TILAK", "sub": ["WITH JACKS, RICKELTON AND DE KOCK"]}]),
 "srh": ("Before the list, what Sunrisers already have. Abhishek, Ishan Kishan and Klaasen are kept. Khaleel and Ellis arrived in a trade. But Cummins is not confirmed for the season, and Ishan Kishan led the side last year when he was out.",
         [{"tag": "KEPT", "head": "ABHISHEK · KISHAN · KLAASEN", "sub": ["THE TOP OF THE ORDER IS STILL THERE"]},
          {"tag": "TRADED IN", "head": "KHALEEL · ELLIS", "sub": ["TRADE WITH CHENNAI"]},
          {"tag": "OPEN QUESTION", "head": "CUMMINS NOT CONFIRMED", "sub": ["KISHAN LED THE SIDE IN 2026", "WHEN HE WAS OUT"], "hot": True}]),
 "csk": ("Before the list, what Chennai already have. Gaikwad, Samson, Dube and Brevis are kept, and Livingstone and Edwards have arrived. Zaheer Khan is the new head coach, in place of Fleming.",
         [{"tag": "KEPT", "head": "GAIKWAD · SAMSON · DUBE · BREVIS", "sub": ["THE BATTING CORE IS STILL THERE"]},
          {"tag": "TRADED IN", "head": "LIVINGSTONE · EDWARDS", "sub": ["TRADE WITH HYDERABAD"]},
          {"tag": "NEW HEAD COACH", "head": "ZAHEER KHAN", "sub": ["REPLACES STEPHEN FLEMING"], "hot": True}]),
 "lsg": ("Before the list, what Lucknow already have. Marsh, Markram, Pooran, Inglis and Curran are kept. Curran came in for Shami, and Pant went to Delhi. No captain is confirmed.",
         [{"tag": "KEPT, FIVE OVERSEAS", "head": "MARSH · MARKRAM · POORAN", "sub": ["WITH INGLIS AND CURRAN"]},
          {"tag": "THE TRADES", "head": "CURRAN IN, SHAMI OUT", "sub": ["PANT TO DELHI FOR KULDEEP"]},
          {"tag": "THE GAP", "head": "NO CAPTAIN NAMED", "sub": ["PANT HAS GONE"], "hot": True}]),
}
def block(team, label):
    vo, rows = B[team]
    return {"vo": vo, "scene": {"type": "ap_core", "lines": [{"t": "WHAT THEY"}, {"t": "ALREADY HAVE", "c": "gold"}], "rows": rows}, "sfx": [{"kind": "whoosh", "at": .02}]}
def apply(short, team, SRC_, DSC):
    short.insert(2, block(team, ""))
    SRC_.append(SRC[team])
    i = DSC.rfind("\n\n#")
    return DSC[:i] + "\n- " + SRC[team] + DSC[i:]
