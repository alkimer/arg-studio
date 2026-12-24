#!/bin/bash
cd ~/UnityProjects/ARG2026 && "/Applications/Unity Hub.app/Contents/Resources/unity" command script eval --code "$(cat $1)" --result-only | python3 -c "
import json,sys
s=sys.stdin.read()
try:
  d=json.loads(s); print(d[:14000] if isinstance(d,str) else json.dumps(d,indent=1)[:3000])
except Exception: print(s[:14000])"
