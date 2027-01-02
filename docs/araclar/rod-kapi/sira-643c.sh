cd ~/projects/zepleron/docs/araclar/rod-kapi; O=/storage/emulated/0/Download/rod-yayin/643ea7df
while ! grep -q HEPSI $O/ozet.txt; do sleep 5; done
bash kapi.sh "firtina sahne-1280x633 tr"; echo HEPSI3 >> $O/ozet.txt
