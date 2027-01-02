#!/data/data/com.termux/files/usr/bin/bash
# aynı sürükleme, adb ile her karede olay: x0 y0 x1 y1 tekrar
for i in $(seq $5); do adb shell input swipe $1 $2 $3 $4 4000; sleep 1.5; done
