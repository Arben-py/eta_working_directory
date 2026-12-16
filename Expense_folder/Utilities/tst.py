from responsive import Responsive
import customtkinter as ctk


def test_resolution(width, height):
    window = ctk.CTk()
    window.withdraw()

    # Simulate the screen resolution
    window.winfo_screenwidth = lambda: width
    window.winfo_screenheight = lambda: height

    responsive = Responsive(window)

    print(f"\nTesting resolution: {width}x{height}")
    print(f"Width ratio: {responsive.width_ratio}")
    print(f"Height ratio: {responsive.height_ratio}")
    print(f"Font ratio: {responsive.font_ratio}")

    print(f"Scaled width (500): {responsive.scale_w(500)}")
    print(f"Scaled height (300): {responsive.scale_h(300)}")
    print(f"Scaled font (16): {responsive.scale_font(16)}")
    print(f"Scaled padx (20): {responsive.scale_padx(20)}")
    print(f"Scaled pady (20): {responsive.scale_pady(20)}")

    window.destroy()


def main():
    resolutions = [
        (1920, 1080),
        (1680, 1050),
        (1600, 900),
        (1366, 768),
        (1280, 720),
        (2560, 1440),
        (3440, 1440),
        (3840, 2160),
    ]

    for width, height in resolutions:
        test_resolution(width, height)


if __name__ == "__main__":
    main()