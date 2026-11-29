"""Gera radar/dados.csv a partir da coleção radar_vb do Firestore (leitura pública).
Uma linha por item do radar: Data, Tipo, Imobiliária, Gestor, Corretor, Visitas."""
import csv, json, os, urllib.request

KEY = "AIzaSyBvpt12SiwXXdUbcIu3G0O1d6v0hZZrzpk"
URL = ("https://firestore.googleapis.com/v1/projects/painel-clientes-9e7c1/databases/(default)"
       "/documents/radar_vb?pageSize=300&key=" + KEY)

def val(v):
    if "stringValue" in v: return v["stringValue"]
    if "integerValue" in v: return int(v["integerValue"])
    if "doubleValue" in v: return v["doubleValue"]
    if "arrayValue" in v: return [val(x) for x in v["arrayValue"].get("values", [])]
    if "mapValue" in v: return {k: val(x) for k, x in v["mapValue"].get("fields", {}).items()}
    return None

docs, token = [], None
while True:
    with urllib.request.urlopen(URL + (f"&pageToken={token}" if token else ""), timeout=30) as r:
        j = json.load(r)
    docs += [{k: val(x) for k, x in d.get("fields", {}).items()} for d in j.get("documents", [])]
    token = j.get("nextPageToken")
    if not token: break

rows = []
for d in sorted(docs, key=lambda d: d.get("data", "")):
    if not isinstance(d.get("data"), str) or not isinstance(d.get("empresas"), list): continue
    y, m, dd = d["data"].split("-"); br = f"{dd}/{m}/{y}"
    emp = [e for e in d["empresas"] if isinstance(e, dict)]
    total = d.get("total") or sum(int(e.get("n") or 0) for e in emp)
    rows.append([br, "Total informado", "", "", "", total])
    rows += [[br, "Empresa", e.get("nome", ""), "", "", e.get("n", 0)] for e in emp]
    rows += [[br, "Corretor Barreto", "Barreto", b.get("equipe", ""), b.get("corretor", ""), b.get("n", 0)]
             for b in (d.get("barreto") or []) if isinstance(b, dict)]

os.makedirs("radar", exist_ok=True)
with open("radar/dados.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Data", "Tipo", "Imobiliária", "Gestor", "Corretor", "Visitas"])
    w.writerows(rows)
print(f"{len(docs)} radares, {len(rows)} linhas")
