#!/data/data/com.termux/files/usr/bin/bash
# surukle.sh <x0> <y0> <x1> <y1> <tekrar>: köşeden başlayıp tahtada dolaşan 5 sn tek parmak
J=$(python3 -c "
import sys,json,math
x0,y0,x1,y1=map(int,sys.argv[1:5]);p=[[x0,y0]]
for i in range(1,61):
  a=i/60*6*math.pi; r=.5-.5*math.cos(a); p.append([round(x0+(x1-x0)*r),round(y0+(y1-y0)*(.5-.5*math.cos(a*1.5)))])
print(json.dumps([{'points':p,'start':0,'duration':5000}]))" $1 $2 $3 $4)
for i in $(seq $5); do mw --fast gesture "$J"; sleep 1.5; done
