"""graphic theme values"""
# basic theme of senna: dark background, rounded cards, orange light
BASIC_THEME_NAME = "cards"

GRAPHIC_THEME_COLORS = {
    "background": "#0b0c0f",
    "secondBackground": "#14171c",
    "card": "#24272e",
    "secondCard": "#1a1c21",
    "line": "#343943",
    "text": "#f3f5f7",
    "quietText": "#a2a9b3",
    "accent": "#ff8a3d",
    "accentText": "#101215",
    "secondAccent": "#3fa9f5",
    "track": "#3a3f48",
    "good": "#5fd38d",
    "warning": "#ffc247",
    "error": "#ff7583"
}

# fonts by order of preference: the first one found on the computer is used
GRAPHIC_THEME_FONTS = {
    "text": ["Inter", "Segoe UI", "DejaVu Sans", "Helvetica Neue"],
    "title": ["Inter", "Segoe UI", "DejaVu Sans", "Helvetica Neue"],
    "icon": ["Segoe UI Symbol", "DejaVu Sans", "Apple Symbols"]
}

# sizes in pixels
GRAPHIC_THEME_SIZES = {
    "text": 15,
    "smallText": 13,
    "title": 18,
    "bigText": 36,
    "radius": 20,
    "border": 1,
    "margin": 18,
    "gauge": 13
}

# decorations: soft shadow under the cards, light in the cards, thin border, luminous corners, titles in capital letters
GRAPHIC_THEME_OPTIONS = {
    "shadow": True,
    "light": True,
    "border": False,
    "corners": False,
    "upperTitle": False
}

# percentages from which a gauge takes the warning color, then the error color
GRAPHIC_WARNING_PERCENTAGE = 75
GRAPHIC_ERROR_PERCENTAGE = 90
