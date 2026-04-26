from PIL import Image, ImageDraw, ImageFont
import os

def create_professional_icon():
    # Create a 256x256 professional icon
    size = (256, 256)
    icon = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)

    # Professional color scheme
    primary_blue = (41, 128, 185)    # Professional blue
    secondary_blue = (52, 152, 219)  # Lighter blue
    accent_red = (231, 76, 60)       # Security red
    dark_gray = (44, 62, 80)         # Dark professional gray
    light_gray = (149, 165, 166)     # Light accent

    # Draw main shield background with gradient effect
    shield_points = [
        (128, 40),   # Top point
        (190, 90),   # Top right
        (210, 140),  # Right middle
        (190, 200),  # Bottom right
        (128, 220),  # Bottom point
        (66, 200),   # Bottom left
        (46, 140),   # Left middle
        (66, 90)     # Top left
    ]

    # Draw shield with professional gradient
    for i in range(len(shield_points)):
        next_i = (i + 1) % len(shield_points)
        draw.polygon([shield_points[i], shield_points[next_i], (128, 130)],
                    fill=primary_blue)

    # Draw shield outline
    draw.polygon(shield_points, outline=secondary_blue, width=3)

    # Add professional highlights
    highlight_points = [(70, 70), (90, 100), (186, 100), (166, 130)]
    for point in highlight_points:
        draw.ellipse([point[0]-3, point[1]-3, point[0]+3, point[1]+3],
                    fill=light_gray)

    # Draw professional lock
    lock_body = [110, 130, 146, 170]  # [x1, y1, x2, y2]
    draw.rectangle(lock_body, fill=accent_red, outline=dark_gray, width=2)

    # Draw lock shackle (U-shaped part) - more professional
    draw.arc([118, 110, 138, 135], start=0, end=180, fill=accent_red, width=6)
    draw.arc([124, 116, 132, 129], start=0, end=180, fill=dark_gray, width=3)

    # Draw keyhole with professional design
    keyhole_center = (128, 150)
    # Main keyhole body
    draw.ellipse([keyhole_center[0]-4, keyhole_center[1]-4,
                 keyhole_center[0]+4, keyhole_center[1]+4],
                fill=dark_gray)
    # Keyhole slot
    draw.rectangle([keyhole_center[0]-2, keyhole_center[1],
                   keyhole_center[0]+2, keyhole_center[1]+6],
                  fill=dark_gray)

    # Add professional text "SECURE" at bottom
    try:
        # Try to use a system font
        font = ImageFont.truetype("arial.ttf", 16)
    except:
        # Fallback to default
        font = ImageFont.load_default()

    # Add subtle watermark
    draw.text((128, 235), "SECURE", fill=secondary_blue, anchor="mm", font=font)

    # Save as ICO file with multiple sizes
    icon.save('app_icon.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])

    # Also save as PNG for reference
    icon.save('app_icon.png', 'PNG')

    print("Professional icon created successfully: app_icon.ico and app_icon.png")

if __name__ == "__main__":
    create_professional_icon()