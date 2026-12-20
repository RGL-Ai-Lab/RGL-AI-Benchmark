"""Offline model response preflight; never executes or approves generated content."""
import argparse
import hashlib
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from referencing import Registry

LIMIT=262144

def unique(pairs):
    out={}
    for key,value in pairs:
        if key in out: raise ValueError("duplicate key")
        out[key]=value
    return out

def reject_constant(value):
    raise ValueError("nonstandard JSON constant")

def strict(value):
    return json.loads(value,object_pairs_hook=unique,parse_constant=reject_constant)

def preflight(body,model,schema):
    result={"response_sha256":hashlib.sha256(body).hexdigest(),"status":"REJECT_OR_REVISE","auto_accept":False,"semantic_review":"NOT_RUN"}
    try:
        if len(body)>LIMIT: raise ValueError("response too large")
        envelope=strict(body)
        if not isinstance(envelope,dict) or envelope.get("model")!=model: raise ValueError("model identity mismatch")
        choices=envelope.get("choices")
        if not isinstance(choices,list) or len(choices)!=1 or not isinstance(choices[0],dict): raise ValueError("expected one choice")
        choice=choices[0]
        if choice.get("finish_reason")!="stop": raise ValueError("nonfinal response")
        message=choice.get("message")
        if not isinstance(message,dict) or not isinstance(message.get("content"),str): raise ValueError("missing text content")
        data=strict(message["content"])
        Draft202012Validator.check_schema(schema)
        if not Draft202012Validator(schema,registry=Registry()).is_valid(data): raise ValueError("schema mismatch")
        result.update(status="REVIEW_REQUIRED",reason="independent semantic verification required")
    except Exception as exc:
        result["reason"]=type(exc).__name__+": "+str(exc)[:240]
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("response",type=Path)
    p.add_argument("schema",type=Path)
    p.add_argument("--model",required=True)
    a=p.parse_args()
    with a.response.open("rb") as f: body=f.read(LIMIT+1)
    if len(body)>LIMIT: p.error("response too large")
    with a.schema.open("rb") as f: raw=f.read(LIMIT+1)
    if len(raw)>LIMIT: p.error("schema too large")
    result=preflight(body,a.model,strict(raw))
    print(json.dumps(result,indent=2))
    return 0 if result["status"]=="REVIEW_REQUIRED" else 2
if __name__=="__main__": raise SystemExit(main())
