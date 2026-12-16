#!/bin/sh
set -eu
main=https://raw.githubusercontent.com/byobot/byobot/main
rm -rf site
mkdir site
cp index.html site/
curl -fsSL -o site/banner_light.svg "$main/brand/byobot_banner_light.svg"
curl -fsSL -o site/banner_dark.svg "$main/brand/byobot_banner_dark.svg"
curl -fsSL -o site/icon.png "$main/apps/ios/Byobot/Assets.xcassets/AppIcon.appiconset/AppIcon.png"
curl -fsSL "$main/brand/mascot.json" | jq -r '.palette["#"].hex as $ink | .palette.w.hex as $white |
  ":root{color-scheme:light dark;--bg:\($white);--fg:\($ink);--accent:\(.accent.light);--pink:\(.accent.light);--on-pink:\($white)}\n" +
  "@media(prefers-color-scheme:dark){:root{--bg:\($ink);--fg:\($white);--accent:\(.accent.dark)}}"' >site/brand.css
