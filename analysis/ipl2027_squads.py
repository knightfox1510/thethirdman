"""Post-retention IPL 2027 squads (Yahoo Sports / Willow list of 17 Nov 2026 plus IPL trade releases), matched to Sportmonks names. Writes data/ipl2027/squads.json."""
import json, os, re, sys, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SQ = {
 "CSK": "Ruturaj Gaikwad, Sanju Samson, Kartik Sharma, Urvil Patel, Sarfaraz Khan, Ayush Mhatre, Dewald Brevis, Noor Ahmad, Akeal Hosein, Mukesh Choudhary, Jamie Overton, Shivam Dube, Ramakrishna Ghosh, Gurjapneet Singh, Anshul Kamboj, Shreyas Gopal, Rahul Chahar, Liam Livingstone, Jack Edwards",
 "MI": "Arshdeep Singh, Ashwani Kumar, Corbin Bosch, Jasprit Bumrah, Mitchell Santner, Naman Dhir, Quinton de Kock, Raghu Sharma, Raj Angad Bawa, Rohit Sharma, Ryan Rickelton, Shardul Thakur, Sherfane Rutherford, Suryakumar Yadav, Tilak Varma, Will Jacks",
 "RCB": "Abhinandan Singh, Kanishk Chouhan, Suyash Sharma, Bhuvneshwar Kumar, Krunal Pandya, Tim David, Devdutt Padikkal, Nuwan Thushara, Venkatesh Iyer, Jacob Duffy, Phil Salt, Vicky Ostwal, Jitesh Sharma, Rajat Patidar, Virat Kohli, Jordan Cox, Rasikh Dar, Yash Dayal, Josh Hazlewood, Romario Shepherd",
 "KKR": "Angkrish Raghuvanshi, Anukul Roy, Cameron Green, Finn Allen, Harshit Rana, Kartik Tyagi, Manish Pandey, Prashant Solanki, Ramandeep Singh, Rinku Singh, Rovman Powell, Sarthak Ranjan, Saurabh Dubey, Sunil Narine, Tim Seifert, Vaibhav Arora, Varun Chakaravarthy",
 "SRH": "Pat Cummins, Abhishek Sharma, Ishan Kishan, Heinrich Klaasen, Nitish Kumar Reddy, Brydon Carse, Salil Arora, Aniket Verma, Harsh Dubey, Smaran Ravichandran, Praful Hinge, Sakib Hussain, Shivang Kumar, Krans Fuletra, Eshan Malinga, Khaleel Ahmed, Nathan Ellis, T Natarajan",
 "RR": "Riyan Parag, Yashasvi Jaiswal, Vaibhav Sooryavanshi, Ravindra Jadeja, Dhruv Jurel, Jofra Archer, Aman Rao Perala, Brijesh Sharma, Nandre Burger, Dasun Shanaka, Donovan Ferreira, Lhuan-dre Pretorius, Ravi Bishnoi, Sandeep Sharma, Shubham Dubey, Sushant Mishra, Yash Punja, Mohammed Shami, M Siddharth",
 "DC": "Ashutosh Sharma, Auqib Nabi, Axar Patel, David Miller, KL Rahul, Kyle Jamieson, Lungi Ngidi, Madhav Tiwari, Mukesh Kumar, Prithvi Shaw, Rishabh Pant, Sameer Rizvi, Tripurana Vijay, Tristan Stubbs, Vipraj Nigam, Zeeshan Ansari",
 "PBKS": "Shreyas Iyer, Marco Jansen, Marcus Stoinis, Hardik Pandya, Shashank Singh, Prabhsimran Singh, Harpreet Brar, Priyansh Arya, Yuzvendra Chahal, Harnoor Pannu, Azmatullah Omarzai, Yash Thakur, V Vyshak, Vishnu Vinod, Ben Dwarshuis, Cooper Connolly, Musheer Khan, Xavier Bartlett, Suryansh Shedge",
 "GT": "Shubman Gill, Sai Sudharsan, Jos Buttler, Gurnoor Brar, R Sai Kishore, Mohammed Siraj, Washington Sundar, Rashid Khan, Kumar Kushagra, Jayant Yadav, Arshad Khan, Kagiso Rabada, Prasidh Krishna, Jason Holder, Nishant Sindhu, Manav Suthar, Rahul Tewatia, Anuj Rawat, Glenn Phillips, Ashok Sharma, Harshal Patel, Tom Banton",
 "LSG": "Abdul Samad, Digvesh Rathi, Nicholas Pooran, Aiden Markram, Josh Inglis, Prince Yadav, Akash Singh, Kuldeep Yadav, Sam Curran, Akshat Raghuvanshi, Mayank Yadav, Shahbaz Ahmed, Arjun Tendulkar, Mitchell Marsh, Arshin Kulkarni, Mohsin Khan, Ayush Badoni, Mukul Choudhary"}
SQ = {k: [x.strip() for x in v.split(",")] for k, v in SQ.items()}
OPEN = {"LSG": (47.45, 7, 3), "KKR": (41.65, 8, 3), "SRH": (40.15, 7, 3), "DC": (39.50, 9, 4), "MI": (32.60, 9, 2), "CSK": (28.05, 6, 2), "RR": (27.05, 6, 3), "PBKS": (18.60, 6, 2), "RCB": (14.15, 5, 1), "GT": (8.75, 3, 2)}
MI_PURSE = 30.25   # declared after the BCCI slot-valuation rule
def norm(s): return re.sub(r"[^a-z ]", "", s.lower().replace("-", " ")).strip()
def build():
    d = pd.read_pickle(f"{R}/data/ipl_balls.pkl"); names = sorted(set(d.batter) | set(d.bowler))
    by_last = {}
    for n in names: by_last.setdefault(norm(n).split()[-1], []).append(n)
    OV = {"KL Rahul": "Lokesh Rahul", "T Natarajan": "T Natarajan", "R Sai Kishore": "Sai Kishore", "Smaran Ravichandran": "Ravichandran Smaran", "M Siddharth": "M Siddharth", "Nitish Kumar Reddy": "Nitish Kumar Reddy", "V Vyshak": "Vyshak Vijaykumar", "Lhuan-dre Pretorius": "Lhuan-dre Pretorius", "Vaibhav Sooryavanshi": "Vaibhav Suryavanshi", "Tripurana Vijay": "Vijay Tripurana", "Akash Singh": "Akash Maharaj Singh", "Mukul Choudhary": "Mukul DChoudhary"}
    mp, miss = {}, []
    allp = {n for v in SQ.values() for n in v}
    for p in sorted(allp):
        if p in names: mp[p] = p; continue
        if p in OV and OV[p] in names: mp[p] = OV[p]; continue
        last = norm(p).split()[-1]; fi = norm(p)[0]
        c = [n for n in by_last.get(last, []) if norm(n)[0] == fi] or [n for n in names if norm(n) == norm(p)]
        if len(c) == 1: mp[p] = c[0]
        else: miss.append((p, c, by_last.get(last, [])))
    return mp, miss
if __name__ == "__main__":
    mp, miss = build(); print("matched", len(mp), "unmatched", len(miss))
    for m in miss: print(" ", m)
    for k, v in SQ.items(): print(k, len(v), "+", OPEN[k][1], "=", len(v) + OPEN[k][1])
    json.dump({"teams": SQ, "open": {k: {"purse_cr": v[0], "slots": v[1], "overseas_slots": v[2]} for k, v in OPEN.items()}, "name_map": mp, "unmatched": [m[0] for m in miss]}, open(f"{R}/data/ipl2027/squads.json", "w"), indent=1, ensure_ascii=False)
