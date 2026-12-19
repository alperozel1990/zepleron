#!/data/data/com.termux/files/usr/bin/bash
cd ~/projects/zepleron-website
aiteam review --diff-file ~/projects/zepleron/.argon/zp.diff --author claude --mate gemini --focus "$(cat ~/projects/zepleron/.argon/focus.txt)" > ~/projects/zepleron/.argon/review.txt 2>&1
echo "rc=$?" >> ~/projects/zepleron/.argon/review.txt
