# oyunun çıkışına bas (sayfaya dön)
import sys,subprocess,re,time
t=subprocess.run(["mw","tree"],capture_output=True,text=True).stdout
m=re.search(r'Button \(Çıkış\) \[(\d+),(\d+)-(\d+),(\d+)\]',t)
if m: a=list(map(int,m.groups())); subprocess.run(["mw","tap",str((a[0]+a[2])//2),str((a[1]+a[3])//2)],stdout=-3); time.sleep(2)
