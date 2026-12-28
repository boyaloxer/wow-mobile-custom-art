# Custom Art for WoW Mobile

Your own art on your [WoW Mobile](https://github.com/boyaloxer/wow-mobile) phone: behind the screen, on the lock screen, and as the phone itself.

- **Backgrounds.** Any picture. Zoom it, move it, make it darker.
- **Frames.** A picture with a hole for the screen becomes your phone. The screen takes the shape of the hole: slim, wide or odd.
- **Fonts.** Eleven for the whole phone, and any .ttf of your own. Each is sized so that everything still fits.
- **Buttons.** Drag the side button and the home button where you want them, on any phone. Make them invisible to lay them over buttons in your art.

## How to add a picture

1. Get [WoW Mobile](https://github.com/boyaloxer/wow-mobile), this addon, and the
   [Charging Dock](https://github.com/boyaloxer/wow-mobile-market/tree/main/dock) for your computer.
2. In the Charging Dock open **Custom Art** and add your pictures. It turns them into what the game can show. They stay on your computer.
3. Restart WoW. The game only finds new pictures when it starts.
4. On your phone, open Custom Art and choose.

### Fonts

Add a `.ttf` file in the Charging Dock under **Custom Art**. It is measured and sized to fit the phone. If the font comes in more weights, add its medium
and bold files too: they are put together by themselves. It needs all the usual letters, digits and signs. `.otf` files don't work.

## Sizes

| | Canvas | Screen opening |
|---|---|---|
| Phone frame | 1024 x 1536 | 588 x 1240, starting 130 from the top |
| Tablet frame | 1024 x 1280 | 780 x 1040, starting 100 from the top |
| Phone background | 1024 x 2160 | |
| Tablet background | 1536 x 2048 | |

These are good starting points, not rules: the Charging Dock measures the opening, and the screen takes its shape. Anything over 2048 pixels on a side
is made smaller. You can add up to 60 pictures.

What makes a frame work:

- **An empty opening.** Fully see-through, with no glass, glare or icons in it.
- **Closed all the way around.** If the opening reaches the edge of the picture, it can't be found.
- **Straight from the front.** No tilt or perspective.
- **No opening?** Then you draw the screen's place in the Charging Dock. It can also take away a plain background around the frame.
- **Careful with full circles.** Very round openings cut off what apps show in the corners.

## Making art with an AI

Copy one of these and put your idea in the brackets.

**Phone frame**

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

**Background**

```text
Create a phone wallpaper: [a misty elven forest at night].

Canvas: 1024 x 2160 pixels, portrait, filling the whole image edge to edge.
No text, logos, borders, phone or interface elements.
Keep the main subject in the middle, away from the edges, because the sides may be cropped.
Keep the top third and bottom sixth calm and fairly dark, because white text and app icons go over them.
Avoid busy detail and bright white areas.
```

For a tablet, use the sizes from the table.

Many AIs can't make real transparency, and some paint a gray checkerboard instead. Then ask for "the opening and everything outside the frame filled with
flat pure white" in place of the two transparency lines. The Charging Dock takes the white around the frame away, and you draw the screen's place
yourself. Avoid white or very light outer edges on the frame, or they may go too.

A painted button works once you lay an invisible one over it, on your phone under **Buttons**.

## For developers

This app only uses what every addon can: see *Backgrounds, frames and buttons* in the phone's
[DEVELOPERS.md](https://github.com/boyaloxer/wow-mobile/blob/main/DEVELOPERS.md). `python3 tools/test.py` checks it in a simulated game.

License: GPL-2.0-only. The fonts in `Fonts/` are changed versions of Nunito, Lora, Alegreya, Grenze Gotisch, Comic Neue, Caveat, VT323,
Inconsolata and Atkinson Hyperlegible, each under the SIL Open Font License beside it. `tools/make_fonts.py` makes them: it only changes their scale
and line heights, so that each takes the room Inter takes.
