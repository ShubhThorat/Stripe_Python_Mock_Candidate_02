"""Deterministic test inputs; solutions and plaintext stress expectations excluded."""
import random

def make_case(part,index):
    rng=random.Random(267100+part*100+index)
    n=[0,1,2,5,15,40,100,200,400,500][index] if index<10 else rng.randrange(3,45)
    topics=["invoice","invoice.paid","invoice.failed","invoice.paid.late","invoices.paid","payment.ok","payment.failed","Invoice.paid"]
    patterns=topics+["*","invoice.*","payment.*","invoices.*"]
    merchants=["a","b","c"]
    events=[dict(id=f"e{i}",merchant=rng.choice(merchants),topic=rng.choice(topics),time=rng.randrange(30)) for i in range(n)]
    endpoints=[dict(id=f"w{i}",merchant=rng.choice(merchants),topics=rng.choices(patterns if part>1 else topics,k=rng.randrange(5)),enabled=rng.choice([True,True,True,False]),exclude=rng.sample(patterns,rng.randrange(3)),capacity=rng.randrange(4)) for i in range(0 if index==1 else rng.randrange(1,9))]
    if index==2:
        endpoints=[dict(id="w0",merchant="a",topics=["*"] if part>1 else topics)]
        events=[dict(id=f"e{i}",merchant="a",topic="invoice.paid",time=10**12-100+i) for i in range(n)]
    if index==3:
        endpoints=[dict(id="w0",merchant="a",topics=["invoice.*"] if part>1 else ["invoice.paid"])]
        events=[dict(id=f"e{i}",merchant="a",topic="invoice.paid",time=10) for i in range(n)]
    if part>1 and events:
        for i in range(min(n,10)):
            if i%2==0:
                duplicate=dict(events[i],topic=rng.choice(topics),time=rng.randrange(30))
                events.append(duplicate)
    rng.shuffle(events);rng.shuffle(endpoints)
    if part<=2:return events,endpoints
    now=10**12-90 if index==2 else rng.choice([10,20,30,50])
    if index==3:now=20
    attempts=[]
    if endpoints and events:
        for i in range(min(n*3,500)):
            e=rng.choice(events);w=rng.choice(endpoints)
            attempts.append(dict(id=f"a{i-1}" if i%7==1 else f"a{i}",event=e["id"] if i%9 else "missing",endpoint=w["id"],time=max(0,e["time"]+rng.choice([-1,0,2,6,14,50])),result=rng.choice(["ok","retry","retry","permanent"])))
    if index==3:
        attempts=[dict(id=f"a{i}",event="e0",endpoint="w0",time=t,result="retry") for i,t in enumerate([10,11,12,16,24])]
    rng.shuffle(attempts)
    if part==3:return events,endpoints,attempts,now
    return events,endpoints,attempts,now,now+rng.choice([-1,0,1,3,10,100])
