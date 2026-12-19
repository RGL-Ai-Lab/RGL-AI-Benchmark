import json,sys,math,statistics
from decimal import Decimal,InvalidOperation
CASES={"multiply":("17 × 23. Return only the number.","391"),"median":("Median of [-5,-2,0,3]. Return only the number.","-1"),"logic":("All A are B, no B is C. Can A be C? YES or NO.","NO"),"json":("Return only JSON with key result and integer 42.","json42"),"multiply2":("18 × 24. Return only the number.","432"),"median2":("Median of [-8,-4,2,10]. Return only the number.","-1"),"division":("144 / 12. Return only the number.","12"),"logic2":("All A are B. Does all B being A follow? YES or NO.","NO")}
def evaluate(answer,want):
    if not isinstance(answer,str):return False
    s=answer.strip()
    if want=="json42":
        try:
            def pairs(x):
                if len({k for k,v in x})!=len(x):raise ValueError("duplicate key")
                return dict(x)
            v=json.loads(s,object_pairs_hook=pairs)
            return type(v) is dict and set(v)=={"result"} and type(v["result"]) is int and v["result"]==42
        except (ValueError,TypeError):return False
    if want=="NO":return s.upper() in ("NO","NO.")
    try:return Decimal(s.replace(",","."))==Decimal(want)
    except InvalidOperation:return False
def score(rows):
    if not isinstance(rows,list):raise ValueError("expected array")
    groups={};seen=set()
    for r in rows:
        model=r["requested_model"];case=r["case"];t=r["seconds"]
        if not isinstance(model,str) or not model or case not in CASES or (model,case) in seen or type(t) not in (int,float) or not math.isfinite(t) or t<0:raise ValueError("invalid row")
        seen.add((model,case));passed=r.get("actual_model")==model and r.get("completed") is True and evaluate(r.get("answer"),CASES[case][1])
        groups.setdefault(model,[]).append((passed,t))
    return {k:{"passed":sum(x[0] for x in v),"tested":len(v),"total_cases":len(CASES),"median_seconds":statistics.median(x[1] for x in v),"complete_suite":len(v)==len(CASES)} for k,v in groups.items()}
if __name__=="__main__":
    with open(sys.argv[1]) as f:print(json.dumps(score(json.load(f)),indent=2))
