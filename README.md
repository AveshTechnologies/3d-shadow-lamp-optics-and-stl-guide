# 3D Shadow Projection Lamp Optics & Bambu Lab A1 Precision FDM Print Guide

Engineering notes, wall-projection geometry calculator (Python), and calibrated **0.12mm PLA+ Bambu Lab A1 Precision FDM slicer settings** for designing and 3D printing razor-sharp **optical 3D shadow projection lamps**.

- **Full Technical Guide:** https://aveshtech.in/guides/how-3d-shadow-projection-lamps-work/
- **Shop 3D Shadow Projection Lamps (₹999):** https://aveshtech.in/category/shadow-lamps/
- **Printable .STL / .3MF Packs (₹99–₹149):** https://aveshtech.in/category/3d-models/
- **Custom 3D Printing Quote Engine:** https://aveshtech.in/custom-3d-printing

---

## Why Most DIY Shadow Lamps Look Blurry (The Penumbra Problem)

A shadow projection lamp behaves like an inverse pinhole camera. Sharpness is governed by the **penumbra width** $P$ on the wall:

$$P = d_{\text{LED}} \times \frac{L_{\text{wall}} - L_{\text{stencil}}}{L_{\text{stencil}}}$$

Where:
- $d_{\text{LED}}$ = physical emitter diameter of your LED die (a small single-die 3000K warm COB or 5mm clear point-source LED produces crisp edges; frosted bulbs ruin the shadow).
- $L_{\text{stencil}}$ = distance from the LED point source to the 3D-printed baffle stencil.
- $L_{\text{wall}}$ = distance from the LED to the room wall.

**Rule of thumb:** Keep the LED die as small as possible (`<= 2 mm` aperture), avoid diffusing lenses in front of the LED, and print the shadow baffle in **opaque matte black or dark-core PLA+** so internal bounce light does not wash out contrast.

## Included Tools & Guides

- `optics/shadow_projection_calculator.py` — Compute projected wall silhouette height, magnification ratio, and penumbra blur width before slicing.
- `slicer-profiles/0.12mm-corexy-pla-plus.md` — Verified Bambu Lab / Bambu Lab A1 Precision FDM settings for crisp stencil edges with zero stringing.

## Run the Optics Calculator

```bash
python optics/shadow_projection_calculator.py --led-to-stencil 65 --led-to-wall 1500 --stencil-height 95 --led-diameter 2.0
```

---

## About Avesh Technologies

Built and bench-tested at **Avesh Technologies** (Mohali / Chandigarh, India) — maker workshop & engineering lab crafting 3D shadow projection lamps, custom 3D printed enclosures & decor, and 172 ESP32, Arduino, ESP8266 & Raspberry Pi IoT hardware kits.

- **Official Store:** https://aveshtech.in
- **172 IoT & Robotics Projects Hub:** https://aveshtech.in/projects/
- **Custom 3D Printing Quote Engine:** https://aveshtech.in/custom-3d-printing
- **YouTube Demos & Bench Tests:** https://www.youtube.com/@AveshTechnologies
- **LinkedIn:** https://www.linkedin.com/company/aveshtech-in/
- **Instagram:** https://www.instagram.com/aveshtech.in_/
- **Engineering Support:** support@aveshtech.in | WhatsApp: https://wa.me/917988456595

## Free Starter STLs (`starter-stls/`)

Download 3 free functional starter prints tested for Bambu Lab A1 Precision FDM (`0.20mm` PLA+/PETG, 3 walls, no supports):
- `starter-stls/aveshtech-3-slot-desk-cable-clip.stl`
- `starter-stls/aveshtech-esp32-devkit-v1-bench-tray.stl`
- `starter-stls/aveshtech-lamp-usb-cord-clip.stl`

Follow Avesh Technologies: [MakerWorld](https://makerworld.com/en/@aveshtech) · [Printables](https://www.printables.com/@aveshtech_5948488) · [Thingiverse](https://www.thingiverse.com/aveshtech/designs) · [Cults3D](https://cults3d.com/en/users/aveshtech) · [Hackster](https://www.hackster.io/aveshtech) · [DEV.to](https://dev.to/aveshtech) · [Medium](https://medium.com/@aveshtech)
