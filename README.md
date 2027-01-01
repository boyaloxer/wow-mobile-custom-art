# WoW Mobile: Custom Art

Your own art on your phone. An app for [WoW Mobile](https://github.com/boyaloxer/wow-mobile), in World of Warcraft: Forever.

![Custom Art: a phone with a frame of oak and iron, and a forest behind the screen](docs/custom-art.jpg)

- **Backgrounds.** Any picture, for the home screen and the lock screen. The glass takes its colors from it. Zoom it, move it, make it darker.
- **Frames.** A picture with a hole for the screen becomes your phone.
- **Fonts.** Eleven to choose from, or your own.
- **Buttons.** Put the side button and the home button where you want them, or make them invisible to lay them over buttons in your art.

## Install

1. Install [WoW Mobile](https://github.com/boyaloxer/wow-mobile).
2. Press **Code**, then **Download ZIP**. Put the folder from it in `World of Warcraft/_forever_/Interface/AddOns` and rename it to `WoWMobile_CustomArt`.
3. Restart the game, type `/phone` and open Custom Art.

A runed oak frame, for the phone and for a tablet, and a forest at night come with it. They, the fonts and the buttons work right away. Your own pictures and fonts are added with the
[Charging Dock (WoW Mobile Companion App)](https://github.com/boyaloxer/wow-mobile-charging-dock), a small program for Windows and Mac.
**[Download the latest release](https://github.com/boyaloxer/wow-mobile-charging-dock/releases/latest)** (the dock runs on a Mac, but adding pictures has not been tried there yet).

## Adding your own

In the Charging Dock open **Custom Art** and add your files, then restart the game: it only finds new pictures when it starts. They stay on your computer.

Fonts have to be `.ttf`. If yours comes in medium and bold too, add all of them.

## Sizes

| | Canvas | Screen opening |
|---|---|---|
| Phone frame | 1024 x 1536 | 588 x 1240, starting 130 from the top |
| Tablet frame | 1024 x 1280 | 780 x 1040, starting 100 from the top |
| Phone background | 1024 x 2160 | |
| Tablet background | 1536 x 2048 | |

These are good starting points, not rules: the screen takes the shape of your opening.

What makes a frame work:

- **An empty opening.** Fully see-through, with no glass, glare or icons in it.
- **Closed all the way around.** If the opening reaches the edge of the picture, it can't be found.
- **Straight from the front.** No tilt or perspective.
- **No opening?** Then you draw the screen's place in the Charging Dock. It can also take away a plain background around the frame.
- **Careful with full circles.** Very round openings cut off what apps show in the corners.

## Making art with an AI

Open one of these, copy it, and put your idea in the brackets.

<details>
<summary><b>Phone frame</b></summary>

```text
Create a decorative phone frame: [carved oak with iron corners and glowing blue runes].

Canvas: 1024 x 1536 pixels, portrait, PNG with real transparency.
View: perfectly flat and straight from the front. No perspective, tilt, hands, table or scene.
Screen opening: one empty rectangle with slightly rounded corners, 588 pixels wide and 1240 tall, centered left to right, starting 130 pixels from the top. It must be fully transparent, with nothing in or over it: no glass, glare, reflections, icons or text.
Frame: one solid, unbroken piece all the way around the opening. The outer shape can be anything, but must stay at least 20 pixels from every edge of the canvas.
Outside the frame: fully transparent, with no drop shadow or glow.
Optional: paint a round home button centered below the opening, about 90 pixels wide.
Keep details bold and high contrast, because it will be shown small.
```

</details>

<details>
<summary><b>Background</b></summary>

```text
Create a phone wallpaper: [a misty elven forest at night].

Canvas: 1024 x 2160 pixels, portrait, filling the whole image edge to edge.
No text, logos, borders, phone or interface elements.
Keep the main subject in the middle, away from the edges, because the sides may be cropped.
Keep the top third and bottom sixth calm and fairly dark, because white text and app icons go over them.
Avoid busy detail and bright white areas.
```

</details>

For a tablet, use the sizes from the table.

Many AIs can't make real transparency, and some paint a gray checkerboard instead. Then ask for "the opening and everything outside the frame filled with
flat pure white" in place of the two transparency lines. The Charging Dock takes the white around the frame away, and you draw the screen's place
yourself. Avoid white or very light outer edges on the frame, or they may go too.

A painted button works once you lay an invisible one over it, on your phone under **Buttons**.

## For developers

Any addon can add backgrounds, frames and buttons: see [DEVELOPERS.md](https://github.com/boyaloxer/wow-mobile/blob/main/DEVELOPERS.md).
`python3 tools/test.py` runs the app in a simulated game.

## License

Copyright (C) 2026 boyaloxer. Free software under the [GPL-2.0-only](LICENSE).

Forks are welcome. The license asks you to keep the copyright notices, say what you changed, and share your version's source under the same license.
Please also link back here and give your version a name and an icon of its own, so nobody mistakes it for this one.

The fonts in `Fonts/` are changed versions of Nunito, Lora, Alegreya, Grenze Gotisch, Comic Neue, Caveat, VT323,
Inconsolata and Atkinson Hyperlegible, each under the SIL Open Font License beside it. Only
their scale and line heights were changed.

Not affiliated with Blizzard Entertainment.
