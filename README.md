# Custom Art for WoW Mobile

Your own art on your [WoW Mobile](https://github.com/boyaloxer/wow-mobile) phone: behind the screen, on the lock screen, and as the phone itself.

- **Backgrounds.** Any picture. Zoom it, move it, make it darker.
- **Frames.** A picture with a hole for the screen becomes your phone. The screen takes the shape of the hole: slim, wide or odd.
- **Buttons.** Drag the side button and the home button where you want them, on any phone. Make them invisible to lay them over buttons in your art.

## How to add a picture

1. Get [WoW Mobile](https://github.com/boyaloxer/wow-mobile), this addon, and the
   [Charging Dock](https://github.com/boyaloxer/wow-mobile-market/tree/main/dock) for your computer.
2. In the Charging Dock open **Custom Art** and add your pictures. It turns them into what the game can show. They stay on your computer.
3. Restart WoW. The game only finds new pictures when it starts.
4. On your phone, open Custom Art and choose.

The best frame is a PNG with a see-through hole for the screen, up to 2048 pixels on a side (larger ones are made smaller). No hole? Then you draw the screen's place.

## For developers

This app only uses what every addon can: see *Backgrounds, frames and buttons* in the phone's
[DEVELOPERS.md](https://github.com/boyaloxer/wow-mobile/blob/main/DEVELOPERS.md). `python3 tools/test.py` checks it in a simulated game.

License: GPL-2.0-only.
