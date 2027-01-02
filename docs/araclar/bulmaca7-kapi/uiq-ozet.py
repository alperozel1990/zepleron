"""uiq probe'u kapı dökümlerinin hepsinde koşar (tarayıcısız): python3 uiq-ozet.py <oyun> [oyun ...]   ortam: K. Çıktı: K/<oyun>/uiq-ozet.json
Fare görünümünde (sahne / buyuk / tamekran) ERG01'in 48 dp eşiği tek başına ret değildir (kapı, 13 Ara): ayrı sayılır; o eşiği olc.js uygular."""
import json, os, subprocess, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
K = Path(os.environ.get("K", "/storage/emulated/0/Download/bulmaca7-yayin")); kotu = 0
def bir(p):
    r = subprocess.run(["uiq", "probe", str(p), "--json"], capture_output=True, text=True, timeout=60)
    try: return p, json.loads(r.stdout)
    except ValueError: return p, [{"rule_id": "?", "status": "BLOCKED", "msg": (r.stderr or r.stdout)[:200]}]
for o in sys.argv[1:]:
    with ThreadPoolExecutor(2) as ex: xs = list(ex.map(bir, sorted((K / o).glob("probe-*.json"))))
    say, bulgu, muaf = Counter(), [], 0
    for p, rs in xs:
        fare = p.name.startswith(("probe-sahne", "probe-buyuk", "probe-tamekran"))
        for r in rs:
            if r["status"] == "PASS": say["PASS"] += 1
            elif fare and r["rule_id"] == "ERG01": muaf += 1
            else: say[r["status"]] += 1; bulgu.append({k: r.get(k) for k in ("rule_id", "status", "msg", "screen_id", "target")})
    kotu += len(bulgu) + (not xs); (K / o / "uiq-ozet.json").write_text(json.dumps({"dosya": len(xs), "sayim": say, "fare_ERG01_48dp": muaf, "bulgu": bulgu}, ensure_ascii=False, indent=0), encoding="utf-8")
    print("UIQ", o, len(xs), "döküm", dict(say), f"fare ERG01 {muaf}", *[f"\n   {b['rule_id']} {b['status']} {b['screen_id']} {b['msg']}" for b in bulgu[:8]])
sys.exit(bool(kotu))
