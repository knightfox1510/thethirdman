import json,collections
R=json.load(open("data/reference/india_test_series_cricinfo_2026-12-01.json"))
def wl(r):
    if r["winner"]=="India": w,l=r["w_wins"],r["l_wins"]
    elif r["winner"]=="drawn": w=l=r["w_wins"]
    else: w,l=r["l_wins"],r["w_wins"]
    return w,l,r["tests"]-w-l
for r in R: r["W"],r["L"],r["D"]=wl(r)
ix={r["name"]:i for i,r in enumerate(R)}
def find(s):
    m=[i for i,r in enumerate(R) if s in r["name"]]; assert len(m)==1,(s,m); return m[0]
def tot(a,b,adj=None):
    S=R[a:b+1]; W=sum(r["W"] for r in S);L=sum(r["L"] for r in S);D=sum(r["D"] for r in S)
    return dict(series=len(S),tests=W+L+D,W=W,L=L,D=D,sw=sum(r["winner"]=="India" for r in S),sl=sum(r["winner"] not in("India","drawn") for r in S),sd=sum(r["winner"]=="drawn" for r in S))
T={}
T["Kirsten"]=tot(find("India in Sri Lanka Test Series, 2008"),find("India in South Africa Test Series, 2010/11"))
T["Fletcher"]=tot(find("India in West Indies Test Series, 2011"),find("Pataudi Trophy (India in England), 2014"))
T["Shastri director"]=tot(find("(India in Australia), 2014/15"),find("Freedom Trophy (South Africa in India), 2015/16"))
T["Kumble"]=tot(find("India in West Indies Test Series, 2016"),find("Border-Gavaskar Trophy (Australia in India), 2016/17"))
a,b=find("India in Sri Lanka Test Series, 2017"),find("India v New Zealand Test Match (in England), 2021")
T["Shastri head coach (to WTC final 2021)"]=tot(a,b)
T["Shastri head coach (to WTC final 2021)"]["note"]="plus Eng 2021-22 tests 1-4 (2W 1L 1D) not included here"
a,b=find("New Zealand in India Test Series, 2021/22"),find("Anthony de Mello Trophy (England in India), 2023/24")
T["Dravid"]=tot(a,b)
# Pataudi 2021-22 is 2-2 (5): first four under Shastri (2-1-1), fifth under Dravid (lost, i.e. India 2-2 with a L) -> strip it
p=R[find("Pataudi Trophy (India in England), 2021-2022")]
T["Dravid"]["tests"]-=p["tests"];T["Dravid"]["W"]-=p["W"];T["Dravid"]["L"]-=p["L"];T["Dravid"]["D"]-=p["D"]
T["Dravid"]["series"]-=1
T["Dravid"]["note"]="Pataudi 2021-22 split: Shastri 2W1L1D, Dravid 0W1L0D (5th Test); adjustment applied below"
for k in("W","L"): pass
dr=T["Dravid"]; dr["W"]+=0;dr["L"]+=1;dr["tests"]+=1  # 5th Test, a loss
sh=T["Shastri head coach (to WTC final 2021)"]; 
T["Shastri incl Eng 2021 (4 Tests)"]=dict(tests=sh["tests"]+4,W=sh["W"]+2,L=sh["L"]+1,D=sh["D"]+1)
T["Gambhir"]=tot(find("Bangladesh in India Test Series, 2024/25"),len(R)-1)
for k,v in T.items(): v["win_pct"]=round(100*v["W"]/v["tests"],1) if v["tests"] else None
print(json.dumps(T,indent=1))
# claims
print("series lost since Jul 2024:",[ (r["name"],r["score"]) for r in R[find("Bangladesh in India Test Series, 2024/25"):] if r["winner"] not in("India","drawn")])
print("NZ series:",[(r["season"],r["winner"],r["score"]) for r in R if "New Zealand" in r["name"] and "India in New Zealand" in r["name"]])
print("Eng series since 2000:",[(r["season"],r["winner"],r["score"]) for r in R if "India in England" in r["name"] or "(India in England)" in r["name"]][-8:])
print("Home losses:",[(r["season"],r["score"]) for r in R if r["where"]=="home" and r["winner"] not in("India","drawn")])
json.dump(T,open("data/provenance/gambhir_reality_figures.json","w"),indent=1)
