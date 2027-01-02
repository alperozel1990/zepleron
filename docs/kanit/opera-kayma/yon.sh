D=$(claude-mobile-adb | tail -1); case $1 in
yatay) timeout 8 adb -s $D shell 'settings put system accelerometer_rotation 0; settings put system user_rotation 1';;
geri) timeout 8 adb -s $D shell 'settings put system user_rotation 0; settings put system accelerometer_rotation 1; settings get system accelerometer_rotation; settings get system user_rotation';;
esac
