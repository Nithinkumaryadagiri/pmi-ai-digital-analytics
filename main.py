import collections, math
EVENTS=[{"user":1,"step":"view","group":"A"},{"user":1,"step":"buy","group":"A"},{"user":2,"step":"view","group":"A"},{"user":3,"step":"view","group":"B"},{"user":3,"step":"buy","group":"B"},{"user":4,"step":"view","group":"B"},{"user":4,"step":"buy","group":"B"}]
def funnel(events=EVENTS):
    c=collections.Counter(e["step"] for e in events); return dict(c)
def conversion(events=EVENTS):
    f=funnel(events); return round(f.get("buy",0)/f.get("view",1),3)
def ab_test(events=EVENTS):
    out={}
    for g in ["A","B"]:
        ev=[e for e in events if e["group"]==g]; out[g]=conversion(ev)
    return out
def demo(): print(funnel(), conversion(), ab_test())
if __name__=="__main__": demo()
