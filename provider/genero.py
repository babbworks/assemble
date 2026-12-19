"""Genero minimal routing service (staged, outside kernel)."""
import hashlib, json
LANES={"claude":{"external":False},"codex":{"external":False},"muse":{"external":False},"human":{"external":False},"github":{"external":True}}
def fp(b): return hashlib.sha256(json.dumps(b,sort_keys=True).encode()).hexdigest()
class MemoryLog:
    def __init__(self): self._acts=[]; self._seed=set()
    def seed(self,d): self._seed.add(d)
    def has(self,d): return d in self._seed or any(a[0]==d for a in self._acts)
    def append(self,act):
        d="sha256:"+hashlib.sha256(json.dumps(act,sort_keys=True).encode()).hexdigest()
        self._acts.append((d,act)); return d
    def acts(self): return list(self._acts)
class FakeGitHubAdapter:
    """Dry-run GitHub: in-memory issues, no network."""
    def __init__(self): self.issues={}; self.n=0
    def dispatch(self,route,material=b""):
        self.n+=1; eid=f"issue-{self.n}"
        self.issues[eid]={"title":route.get("title") or route["source_digest"],"state":"open","request_key":route["request_key"]}
        return {"external_id":eid,"url":f"fake://github/{eid}"}
    def lookup(self,request_key):
        for eid,v in self.issues.items():
            if v["request_key"]==request_key: return {"external_id":eid,"state":v["state"]}
        return None
class Genero:
    def __init__(self,log,rules,adapters=None):
        self.log=log; self.rules=rules; self.adapters=adapters or {}; self.seen={}
    def _receipt(self,body,status,**kw):
        r={"op":body.get("op","genero.route"),"status":status,"request_key":body.get("request_key"),**kw}
        return r
    def _idem(self,body):
        k=(body.get("principal"),body.get("request_key")); f=fp({x:v for x,v in body.items()})
        if k in self.seen:
            old_f,old_r=self.seen[k]
            if old_f!=f: return self._receipt(body,"refused",rule="idempotency-conflict",layer="service")
            return old_r
        return None
    def _store(self,body,r):
        self.seen[(body.get("principal"),body.get("request_key"))]=(fp(body),r); return r
    def route(self,body):
        body={**body,"op":"genero.route"}
        hit=self._idem(body)
        if hit: return hit
        lane=body.get("lane")
        if lane not in LANES: return self._store(body,self._receipt(body,"refused",rule="undeclared-lane",layer="service"))
        if not self.log.has(body.get("source_digest","")):
            return self._store(body,self._receipt(body,"refused",rule="ghost-source",layer="service"))
        sens=body.get("sensitivity") or "private"
        if LANES[lane]["external"] and sens!="public":
            return self._store(body,self._receipt(body,"refused",rule="sensitivity",layer="service"))
        rule=None
        for r in self.rules:
            m=r.get("match",{})
            if m.get("lane") and m["lane"]!=lane: continue
            if m.get("topic") and m["topic"]!=body.get("topic"): continue
            if r.get("lane")==lane: rule=r; break
        if rule is None:
            return self._store(body,self._receipt(body,"refused",rule="no-routing-rule",layer="service",tried=[r["id"] for r in self.rules]))
        ext={}
        adapter=self.adapters.get(lane)
        if adapter:
            try: ext=adapter.dispatch(body)
            except Exception as e:
                return self._store(body,self._receipt(body,"unknown",rule="adapter-failure",layer="service",reason=str(e),lane=lane))
        act={**body,"rule_id":rule["id"],"rule_version":rule.get("version",1),"sensitivity":sens,**ext}
        try: digest=self.log.append(act)
        except Exception as e:
            rec=getattr(e,"receipt",None)
            if rec: return self._store(body,self._receipt(body,"refused",rule="writer",layer="writer",code=rec.get("code"),reason=rec.get("reason")))
            raise
        pos=getattr(self.log,"last_receipt",None) or {}
        return self._store(body,self._receipt(body,"accepted",lane=lane,rule_id=rule["id"],act_digest=digest,position=pos.get("position"),**ext))
    def _cite(self,body,op,route_key="route_digest"):
        body={**body,"op":op}; hit=self._idem(body)
        if hit: return hit
        if not self.log.has(body.get(route_key,"")):
            return self._store(body,self._receipt(body,"refused",rule="ghost-route",layer="service"))
        digest=self.log.append(body); pos=getattr(self.log,"last_receipt",None) or {}
        return self._store(body,self._receipt(body,"accepted",act_digest=digest,position=pos.get("position")))
    def github_event(self,body): return self._cite(body,"genero.github_event")
    def submit_return(self,body): return self._cite(body,"genero.return")
    def review(self,body): return self._cite({**body,"verdict":body.get("verdict","accept")},"genero.review")
    def join(self,body): return self._cite(body,"genero.join")
    def reconcile(self,body):
        adapter=self.adapters.get(body.get("lane","github"))
        found=adapter.lookup(body["request_key"]) if adapter and hasattr(adapter,"lookup") else None
        return {"op":"genero.reconcile","status":"accepted" if found else "unknown","request_key":body["request_key"],"external":found}
    def list_routes(self):
        routes={}
        for digest,act in self.log.acts():
            if act.get("op")=="genero.route": routes[digest]={**act,"act_digest":digest,"state":"routed","events":[]}
            elif act.get("route_digest") in routes:
                r=routes[act["route_digest"]]; r["events"].append(act.get("op"))
                r["state"]={"genero.return":"returned","genero.review":"reviewed","genero.join":"joined"}.get(act.get("op"),r["state"])
        return list(routes.values())
