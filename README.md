# byobot.app

The home page of [byobot](https://github.com/byobot/byobot). `build.sh` fetches byobot's `brand/mascot.json` and app icon, and `build.py` draws the turtle, the wordmark and the colors from it into `index.html`. GitHub Pages publishes the page on every change here and once a day, so brand changes in byobot reach the page by the next morning.

Run `./build.sh` (it needs `curl` and `python3`) and open `site/index.html` to see it.
