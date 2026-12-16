#!/bin/sh
set -eu
main=https://raw.githubusercontent.com/byobot/byobot/main
rm -rf site
mkdir site
curl -fsSL -o site/icon.png "$main/apps/ios/Byobot/Assets.xcassets/AppIcon.appiconset/AppIcon.png"
curl -fsSL -o site/mascot.json "$main/brand/mascot.json"
python3 build.py site/mascot.json index.html site/index.html
rm site/mascot.json
