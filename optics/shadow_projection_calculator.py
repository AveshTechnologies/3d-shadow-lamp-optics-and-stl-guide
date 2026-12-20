#!/usr/bin/env python3
"""
Optical Wall-Projection & Penumbra Calculator for 3D Shadow Projection Lamps
Open-Source Utility by Avesh Technologies (https://aveshtech.in)
Guide: https://aveshtech.in/guides/how-3d-shadow-projection-lamps-work/
"""

import argparse


def calculate_projection(led_to_stencil_mm: float, led_to_wall_mm: float,
                         stencil_height_mm: float, led_diameter_mm: float) -> dict:
    if led_to_stencil_mm <= 0 or led_to_wall_mm <= led_to_stencil_mm:
        raise ValueError("led_to_wall_mm must be greater than led_to_stencil_mm > 0.")

    magnification = led_to_wall_mm / led_to_stencil_mm
    projected_height_mm = stencil_height_mm * magnification
    penumbra_mm = led_diameter_mm * ((led_to_wall_mm - led_to_stencil_mm) / led_to_stencil_mm)
    sharpness_ratio = projected_height_mm / max(penumbra_mm, 0.01)

    return {
        "magnification": round(magnification, 2),
        "projected_height_cm": round(projected_height_mm / 10.0, 1),
        "penumbra_blur_mm": round(penumbra_mm, 1),
        "sharpness_score": "Crisp" if penumbra_mm <= 45 else ("Moderate" if penumbra_mm <= 80 else "Soft/Blurry"),
        "ratio": round(sharpness_ratio, 1),
    }


def main():
    parser = argparse.ArgumentParser(description="Calculate 3D shadow lamp projection size and edge sharpness.")
    parser.add_argument("--led-to-stencil", type=float, default=65.0, help="Distance from LED to stencil plate (mm)")
    parser.add_argument("--led-to-wall", type=float, default=1500.0, help="Distance from LED to wall (mm)")
    parser.add_argument("--stencil-height", type=float, default=95.0, help="Cutout artwork height on stencil (mm)")
    parser.add_argument("--led-diameter", type=float, default=2.0, help="Effective LED emitter diameter (mm)")
    args = parser.parse_args()

    res = calculate_projection(args.led_to_stencil, args.led_to_wall, args.stencil_height, args.led_diameter)
    print("=== Avesh Technologies Shadow Lamp Optics Report ===")
    print(f"Magnification Factor : {res['magnification']}x")
    print(f"Wall Silhouette Size : {res['projected_height_cm']} cm")
    print(f"Edge Penumbra Blur   : {res['penumbra_blur_mm']} mm ({res['sharpness_score']})")
    print("Tip: Reduce LED emitter diameter or add a 2mm matte black aperture mask for sharper edges.")


if __name__ == "__main__":
    main()
