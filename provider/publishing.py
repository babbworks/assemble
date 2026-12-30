"""Publishing/Filing service layer (staged, dry-run destination only).

Log seam: `log` object with has(digest), append(act)->digest, acts().
Real Writer adapter: provider/writer_log.py WriterLog (judged acts);
tests also keep in-memory labelled synthetic seam.
Sensitivity fail-closed: missing = private, private never publishes.
The log fold (log.sensitivity_of) is authoritative when present: it
counts lowering assertions only from authorized, identity-verified
assertors (see writer_log.py). A caller-supplied sensitivity (the
explicit argument, or a body field) can only raise classification,
never lower it below the fold. The explicit argument stands alone
only on the synthetic MemoryLog seam, which has no fold and is
labelled synthetic in tests; it is not a request field.
"""
import hashlib, json, pathlib, re, time
DIGEST_RE=re.compile(r"^sha256:[0-9a-f]{64}$")
NAME_RE=re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
PUBLIC_DESTINATIONS={"site","github-issue"}
SENSITIVITY_LEVELS={"public":0,"internal":1,"private":2}
def _more_private(a,b):
    """The more private of two sensitivity values; unknown = private."""
    if a not in SENSITIVITY_LEVELS: return "private"
    if b is None: return a
    if b not in SENSITIVITY_LEVELS: return "private"
    return a if SENSITIVITY_LEVELS[a]>=SENSITIVITY_LEVELS[b] else b
INTERNAL_DESTINATIONS={"local-folder","board"}

def digest_of(obj):
    return "sha256:"+hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def refused(op,reason,rule=None):
    return {"status":"refused","operation":op,"layer":"service","rule":rule,"reason":reason}

class LocalFolderAdapter:
    """Dry-run destination: writes material+receipt into a folder."""
    name="local-folder"
    def __init__(self,root,earlier=None):
        self.root=pathlib.Path(root)
        self.earlier=earlier  # where copies were written before board folders
    @classmethod
    def for_board(cls,base,board):
        """Boards do not share files: a retraction sees only its own log."""
        if not isinstance(board,str) or not NAME_RE.fullmatch(board):
            raise ValueError("board name cannot be a folder")
        return cls(pathlib.Path(base)/board,earlier=pathlib.Path(base))
    def _file(self,external_id,suffix):
        # ids come back from the log, so they are checked before any path
        if not isinstance(external_id,str) or not re.fullmatch(r"[0-9a-f]{16}",external_id):
            raise ValueError("not an id this destination gave")
        return self.root/f"{external_id}{suffix}"
    def _files(self,external_id,sources=()):
        """(files that are ours to remove, whether another's older copy
        stays). The last is None when an older copy's origin cannot be
        told."""
        files=[self._file(external_id,s) for s in (".md",".receipt.json")]
        if not self.earlier: return files,False
        # the top level was shared by every board
        old=[self.earlier/p.name for p in files]
        if not any(p.exists() for p in old): return files,False
        try: named=json.loads(old[1].read_text())["source_digest"]
        except (OSError,ValueError,KeyError,TypeError): named=None
        if not (isinstance(named,str) and DIGEST_RE.fullmatch(named)):
            return files,None
        if named in sources: return files+old,False
        return files,True
    def identify(self,material):
        """The id this destination will give, known before writing."""
        return hashlib.sha256(material).hexdigest()[:16]
    def publish(self,material,metadata):
        self.root.mkdir(parents=True,exist_ok=True)
        ext=self.identify(material)
        (self.root/f"{ext}.md").write_bytes(material)
        (self.root/f"{ext}.receipt.json").write_text(json.dumps(metadata,sort_keys=True))
        return {"external_id":ext,"url":None,"timestamp":int(time.time())}
    def _unclear(self,external_id):
        raise ValueError(f"cannot tell whose {self.earlier/external_id}.md is; remove it by hand")
    def holds(self,external_id,sources=()):
        files,stays=self._files(external_id,sources)
        if any(p.exists() for p in files): return True
        if stays is None: self._unclear(external_id)
        return False
    def retract(self,external_id,sources=()):
        files,stays=self._files(external_id,sources)
        present=[p for p in files if p.exists()]
        for p in present: p.unlink()  # our own go whatever the older one is
        if stays is None: self._unclear(external_id)
        if stays: return "kept-shared"
        return "removed" if present else "already-absent"

class MemoryLog:
    """Synthetic labelled log seam for tests."""
    def __init__(self): self._acts=[]; self._digests=set()
    def seed(self,digest): self._digests.add(digest)
    def has(self,digest): return digest in self._digests
    def append(self,act):
        act={k:v for k,v in act.items() if not k.startswith('_')}
        d=digest_of(act); self._acts.append((d,act)); self._digests.add(d); return d
    def acts(self): return list(self._acts)

class PublishingFiling:
    def __init__(self,log,adapters,authorized_assertors=None):
        self.log=log; self.adapters=adapters; self.keys={}
        # Passed to the log fold: principals authorized to lower
        # sensitivity when identity-verified (e.g. grant holders).
        self.authorized_assertors=authorized_assertors
    def _idem(self,op,body):
        key=(body.get("principal"),body.get("request_key"))
        if not body.get("request_key"): return refused(op,"request_key required","request-key")
        fp=digest_of({k:v for k,v in body.items() if k!="request_key"})
        if key in self.keys:
            old_fp,receipt=self.keys[key]
            if old_fp!=fp: return refused(op,"request_key reused with changed payload","idempotency-conflict")
            return receipt
        return (key,fp)
    def _append_failure(self,op,e):
        if type(e).__name__=="Conflict":
            return refused(op,"request_key reused with changed payload","idempotency-conflict")
        if type(e).__name__=="WriterRefused":
            r=e.receipt
            return {"status":"refused","operation":op,"layer":"writer",
                    "code":r.get("code"),"reason":r.get("reason"),
                    "request_key":r.get("request_key")}
        raise e
    def _store(self,keyfp,receipt):
        if isinstance(keyfp,tuple): self.keys[keyfp[0]]=(keyfp[1],receipt)
        return receipt
    def publish(self,body,material=b"",sensitivity=None):
        op="publishing.publish"; idem=self._idem(op,body)
        if isinstance(idem,dict): return idem
        fold=None
        if hasattr(self.log,"sensitivity_of"):
            try:
                fold=self.log.sensitivity_of(
                    body.get("source_digest",""),
                    authorized_assertors=self.authorized_assertors)
            except TypeError:  # older log seam without the parameter
                fold=self.log.sensitivity_of(body.get("source_digest",""))
        if fold is not None:
            # Fold is authoritative. Caller-supplied values (explicit
            # argument, body field) may only raise, never lower: an
            # unverified caller cannot declassify private material
            # by naming a lower sensitivity in the request.
            sens=_more_private(fold,sensitivity)
            sens=_more_private(sens,body.get("sensitivity"))
        else:
            # No fold (synthetic seam, or ghost source): explicit
            # argument if given, else missing = private. A body
            # field alone never classifies material as publishable.
            sens=sensitivity or "private"
            if sens not in SENSITIVITY_LEVELS: sens="private"
        dest=body.get("destination")
        if sens=="private": return refused(op,"private material never publishes","sensitivity")
        if sens=="internal" and dest in PUBLIC_DESTINATIONS:
            return refused(op,"internal material cannot publish to public destination","sensitivity")
        if dest not in PUBLIC_DESTINATIONS|INTERNAL_DESTINATIONS:
            return refused(op,f"unknown destination {dest}","destination")
        if not DIGEST_RE.match(body.get("source_digest","")) or not self.log.has(body["source_digest"]):
            return refused(op,"source digest not in log","ghost-source")
        if not material and hasattr(self.log,"material_of"):
            material=self.log.material_of(body["source_digest"])
        adapter=self.adapters.get(dest)
        if adapter is None:
            return {"status":"unknown","operation":op,"reason":"destination adapter unavailable","reconcile":"retry same request_key"}
        # The log first: nothing leaves without a record of it. The act holds
        # only what is known beforehand, so a later retry is the same act.
        ext={"external_id":adapter.identify(material),"url":None}
        act={"op":op,"kind":"publication","source_digest":body["source_digest"],"destination":dest,
             "request_key":body["request_key"],"principal":body.get("principal"),
             "sensitivity":sens,"title":body.get("title"),"_material":material,**ext}
        try: d=self.log.append(act)
        except Exception as e: return self._append_failure(op,e)
        if self._retraction(d):
            return {"status":"accepted","operation":op,"act_digest":d,
                    "destination_state":"retracted","request_key":body["request_key"]}
        try: wrote=adapter.publish(material,{"source_digest":body["source_digest"],"title":body.get("title")})
        except Exception as e:
            return {"status":"unknown","operation":op,"act_digest":d,
                    "reason":f"recorded, destination failure: {e}",
                    "reconcile":"retry same request_key; it writes the destination"}
        if self._retraction(d):  # retracted while we were writing
            try: self._remove(d)
            except Exception as e:
                return {"status":"unknown","operation":op,"act_digest":d,
                        "reason":f"retracted, destination failure: {e}",
                        "reconcile":"retract again; it removes the copy"}
            return {"status":"accepted","operation":op,"act_digest":d,
                    "destination_state":"retracted","request_key":body["request_key"]}
        ext={**ext,**wrote}
        return self._store(idem,{"status":"accepted","operation":op,"request_key":body["request_key"],
            "source_digest":body["source_digest"],"destination":dest,"act_digest":d,
            "material_digest":"sha256:"+hashlib.sha256(material).hexdigest(),
            "position":getattr(getattr(self.log,"last_receipt",None),"get",lambda k:None)("position"),**ext})
    def retract(self,body):
        op="publishing.retract"; idem=self._idem(op,body)
        if isinstance(idem,dict): return idem
        pub=body.get("publication_digest")
        acts=dict(self.log.acts())
        if pub not in acts or acts[pub].get("op")!="publishing.publish":
            return refused(op,"publication not in log","ghost-publication")
        if acts[pub]["destination"] not in self.adapters:
            return {"status":"unknown","operation":op,"reason":"destination adapter unavailable","reconcile":"retry same request_key"}
        done=self._retraction(pub)
        ours=not done or (done.get("request_key"),done.get("principal"))==(body["request_key"],body.get("principal"))
        d=None
        if ours:
            try: d=self.log.append({"op":op,"kind":"publication","publication_digest":pub,"reason":body.get("reason"),"request_key":body["request_key"],"principal":body.get("principal"),"sensitivity":"public"})
            except Exception as e: return self._append_failure(op,e)
        # also for someone else's retraction: its removal may have failed
        try: state=self._remove(pub)
        except Exception as e:
            return {"status":"unknown","operation":op,"act_digest":d,
                    "reason":f"recorded, destination failure: {e}",
                    "reconcile":"retry; it removes the copy"}
        if not ours: return refused(op,"already retracted","retraction-state")
        return self._store(idem,{"status":"accepted","operation":op,"act_digest":d,"destination_state":state})
    def _shared(self,publication,acts):
        """Another live publication is the same file at the same place."""
        mine=acts[publication]
        return any(d!=publication and a.get("op")=="publishing.publish"
                   and (a.get("destination"),a.get("external_id"))==(mine["destination"],mine["external_id"])
                   and not self._retraction(d) for d,a in acts.items())
    def _sources(self,publication,acts):
        """Every source this board has published as that file."""
        mine=acts[publication]
        return {a["source_digest"] for a in acts.values()
                if a.get("op")=="publishing.publish"
                and isinstance(a.get("source_digest"),str)
                and DIGEST_RE.fullmatch(a["source_digest"])
                and (a.get("destination"),a.get("external_id"))==(mine["destination"],mine["external_id"])}
    def _remove(self,publication):
        acts=dict(self.log.acts())
        if self._shared(publication,acts): return "kept-shared"
        mine=acts[publication]
        return self.adapters[mine["destination"]].retract(mine["external_id"],self._sources(publication,acts))
    def _retraction(self,publication):
        for _,a in self.log.acts():
            if a.get("op")=="publishing.retract" and a.get("publication_digest")==publication:
                return a
        return None
    def file(self,body):
        op="filing.file"; idem=self._idem(op,body)
        if isinstance(idem,dict): return idem
        if not NAME_RE.match(body.get("collection","")):
            return refused(op,"invalid collection name","collection-name")
        if not self.log.has(body.get("source_digest","")):
            return refused(op,"source digest not in log","ghost-source")
        try: d=self.log.append({"op":op,"kind":"filing","source_digest":body["source_digest"],"collection":body["collection"],"principal":body.get("principal"),"request_key":body["request_key"],"sensitivity":body.get("sensitivity") or "internal"})
        except Exception as e: return self._append_failure(op,e)
        return self._store(idem,{"status":"accepted","operation":op,"act_digest":d,"collection":body["collection"]})
    def move(self,body):
        op="filing.move"; idem=self._idem(op,body)
        if isinstance(idem,dict): return idem
        if not NAME_RE.match(body.get("to_collection","")):
            return refused(op,"invalid collection name","collection-name")
        acts=dict(self.log.acts()); fd=body.get("filing_digest")
        if fd not in acts or acts[fd].get("op")!="filing.file":
            return refused(op,"filing not in log","ghost-filing")
        try: d=self.log.append({"op":op,"kind":"filing","filing_digest":fd,"source_digest":acts[fd]["source_digest"],"collection":body["to_collection"],"principal":body.get("principal"),"request_key":body["request_key"],"sensitivity":body.get("sensitivity") or "internal"})
        except Exception as e: return self._append_failure(op,e)
        return self._store(idem,{"status":"accepted","operation":op,"act_digest":d,"collection":body["to_collection"]})
    def list_publications(self):
        acts=dict(self.log.acts())
        retracted={a["publication_digest"] for a in acts.values() if a.get("op")=="publishing.retract"}
        def status(d,a):
            if d not in retracted: return "published"
            holds=getattr(self.adapters.get(a["destination"]),"holds",None)
            try: left=bool(holds and holds(a.get("external_id"),self._sources(d,acts)) and not self._shared(d,acts))
            except (ValueError,OSError): left=True  # cannot be shown removed
            if left: return "retraction-pending"
            return "retracted"
        return [{"act_digest":d,"status":status(d,a),**a}
                for d,a in acts.items() if a.get("op")=="publishing.publish"]
    def list_filings(self,collection=None):
        latest={}
        for d,a in self.log.acts():
            if a.get("op") in ("filing.file","filing.move"): latest[a["source_digest"]]=(d,a)
        return [{"act_digest":d,**a} for d,a in latest.values() if not collection or a["collection"]==collection]

ROUTES={"/api/publishing/publish":"publish","/api/publishing/retract":"retract",
        "/api/publishing/list":"list_publications","/api/filing/file":"file",
        "/api/filing/move":"move","/api/filing/list":"list_filings"}
