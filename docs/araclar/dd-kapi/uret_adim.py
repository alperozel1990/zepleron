# QA build with the RELEASE turn fee (50/100/150): real commands, the game's own save files -> kayitlar.json.
# tara_adim.py loads them into the RELEASE package. Table 2: the game's own "start at table 2" (paid from the bank).
PK["dir"]=DEPO+"/src/build/dd2-web-qa"; v=V[4]; sayfa(v); ac(v); out={}
HEDEF=[("06-brief","LEVEL_BRIEF",1),("07-escalate","ESCALATE",1),("08-table","ACTION",1),("09-slot-market","SLOT_MARKET",1),("10-result","LEVEL_SETTLE",1),("11-market-l2","MARKETPLACE",2),("12-table-l2","ACTION",2)]
for ad,faz,m in HEDEF:
    r=g("(()=>{const P=__ui.port,E=P.rules.economy; __ui.app.ctx='game'; if(%d>1){P.newRun(1n); localStorage.setItem('dd2.bank','3000'); if(!P.newRunAt(%d))return 'START_AT yok'} else P.newRun(1n); if(!__ui.driveTo('%s',%d,300))return 'ulasmadi '+P.run.phase; P.save(); return [P.run.phase,P.run.level,E.slotCost,E.slotCostMult,localStorage.getItem('dd2.save')]})()"%(m,m,faz,m))
    if not isinstance(r,list) or not r[4]: print("UNKNOWN",ad,r); continue
    assert r[2]==50 and r[3]=={"1":1,"2":2,"3":3},("yayın bedeli değil",r[:4]); print("ok",ad,r[:4],len(r[4]),flush=True)
    out[ad]={"faz":r[0],"masa":r[1],"bedel":r[2],"carpan":r[3],"kayit":r[4]}
json.dump(out,open(D+"/kayitlar.json","w"),ensure_ascii=False,indent=1)
