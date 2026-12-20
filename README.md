# Mahjong Tile Match

A relaxing mahjong tile‑matching solitaire for the web, by **Happy Games** ([@happygames4](https://www.youtube.com/@happygames4)).

**▶ Play in your browser:** [tikohub.github.io/Mahjong-Tile-Match](https://tikohub.github.io/Mahjong-Tile-Match/)

![Mahjong Tile Match — main menu](.github/screenshot.png)

## Features

- **Campaign**: a sequence of hand‑crafted layouts with a running score
- **Endless mode**: unlocks after the campaign is finished
- **Free play**: pick any layout and play at your own pace
- Hints, undo and shuffle, plus combo scoring and best scores per layout
- Original music and sound effects with separate volume controls
- English and Spanish
- Mouse and touch controls; adapts to any screen size and orientation

## Tech

Plain HTML5, CSS and JavaScript in a single page (`index.html`). There is no build step and no external requests: all art, music and sounds ship in the bundle. It is built for [YouTube Playables](https://developers.google.com/youtube/gaming/playables) and also runs standalone in any modern browser.

## Run locally

Open `index.html` in a browser, or serve the folder:

```
python -m http.server 8000
```

Then open http://localhost:8000.
