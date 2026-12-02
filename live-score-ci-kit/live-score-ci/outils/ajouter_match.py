#!/usr/bin/env python3
"""Ajoute un match a Live Score par l'API (remplace curl, identique sous PowerShell et Ubuntu).

    python outils/ajouter_match.py ADRESSE JETON DOMICILE EXTERIEUR SCORE_DOM SCORE_EXT
    python outils/ajouter_match.py http://localhost:8000 monsecret Compilateurs Routeurs 2 0
"""
import json
import sys
import urllib.error
import urllib.request

if len(sys.argv) != 7:
    sys.exit(__doc__)
_, base, jeton, dom, ext, sd, se = sys.argv
corps = json.dumps({"dom": dom, "ext": ext, "sd": sd, "se": se}).encode("utf-8")
req = urllib.request.Request(base.rstrip("/") + "/api/matchs.php", data=corps, method="POST",
                             headers={"Content-Type": "application/json", "X-Token": jeton})
try:
    with urllib.request.urlopen(req, timeout=8) as r:
        print(f"Code {r.status}")
        print(r.read().decode("utf-8", "replace"))
except urllib.error.HTTPError as e:
    print(f"Code {e.code}")
    print(e.read().decode("utf-8", "replace"))
    sys.exit(1)
except Exception as e:
    print("Pas de reponse :", e)
    sys.exit(1)
