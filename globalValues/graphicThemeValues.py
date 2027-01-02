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

# themes of senna, chosen by the user: only the values which are different from the basic theme
GRAPHIC_THEMES = {
    BASIC_THEME_NAME: {},
    "light": {
        "themeColors": {
            "background": "#e6e9ee", "secondBackground": "#f4f6f9", "card": "#ffffff", "secondCard": "#f0f2f6", "line": "#cdd3dc",
            "text": "#1a1d23", "quietText": "#565e6b", "accent": "#c2500f", "accentText": "#ffffff", "secondAccent": "#1f6fb5",
            "track": "#d3d8e0", "good": "#1e7d46", "warning": "#946000", "error": "#c22f43"
        }
    },
    "ocean": {
        "themeColors": {
            "background": "#06151f", "secondBackground": "#0b202e", "card": "#12303f", "secondCard": "#0d2634", "line": "#20495c",
            "text": "#eaf6fb", "quietText": "#98b8c6", "accent": "#35c9e8", "accentText": "#04161d", "secondAccent": "#5b9dff", "track": "#254757"
        }
    },
    "forest": {
        "themeColors": {
            "background": "#09130e", "secondBackground": "#101e17", "card": "#1b2f25", "secondCard": "#14241c", "line": "#2d4a3b",
            "text": "#eff7f1", "quietText": "#9fb8aa", "accent": "#7fd65a", "accentText": "#0b1608", "secondAccent": "#e3b341", "track": "#30493c"
        }
    },
    "sunset": {
        "themeColors": {
            "background": "#170d16", "secondBackground": "#241421", "card": "#372032", "secondCard": "#2a1827", "line": "#56344d",
            "text": "#fdf1ee", "quietText": "#c9a9b4", "accent": "#ff8066", "accentText": "#1f0d10", "secondAccent": "#ffb84d", "track": "#543549"
        }
    },
    "lavender": {
        "themeColors": {
            "background": "#100e1b", "secondBackground": "#191629", "card": "#272240", "secondCard": "#1e1a32", "line": "#3d3660",
            "text": "#f3f0fc", "quietText": "#aea6cb", "accent": "#b39bff", "accentText": "#130e24", "secondAccent": "#ff9bd2", "track": "#3f3862"
        }
    },
    "terminal": {
        "themeColors": {
            "background": "#020503", "secondBackground": "#060c08", "card": "#0a140d", "secondCard": "#07100a", "line": "#1f4d2e",
            "text": "#c9f7d5", "quietText": "#7fae8d", "accent": "#3dfc82", "accentText": "#02140a", "secondAccent": "#35e0e0", "track": "#173322"
        },
        "themeFonts": {"text": ["Cascadia Mono", "Consolas", "DejaVu Sans Mono", "Menlo"], "title": ["Cascadia Mono", "Consolas", "DejaVu Sans Mono", "Menlo"]},
        "themeSizes": {"radius": 4},
        "themeOptions": {"shadow": False, "light": False, "border": True, "corners": True, "upperTitle": True}
    },
    "contrast": {
        "themeColors": {
            "background": "#000000", "secondBackground": "#000000", "card": "#0a0a0a", "secondCard": "#000000", "line": "#ffffff",
            "text": "#ffffff", "quietText": "#e0e0e0", "accent": "#ffd500", "accentText": "#000000", "secondAccent": "#4dd2ff", "track": "#4a4a4a"
        },
        "themeSizes": {"text": 17, "smallText": 15, "title": 20, "border": 2},
        "themeOptions": {"shadow": False, "light": False, "border": True}
    }
}

# folder of the themes of the user in the folder .senna: one json file by theme, easy to modify
GRAPHIC_THEMES_FOLDER_NAME = "graphicThemes"
GRAPHIC_THEMES_LOG_FILE_NAME = "graphicThemes.log"

# maximum number of characters of the name of a theme, and maximum number of themes of the user
MAX_GRAPHIC_THEME_NAME_LENGTH = 50
MAX_GRAPHIC_THEMES = 100

# contrast between two colors, from 1 (same color) to 21 (black and white): under these values, a text is hard to read
GRAPHIC_TEXT_CONTRAST = 4.5
GRAPHIC_QUIET_TEXT_CONTRAST = 3

# texts written on a color: the first one on a light color, the second one on a dark color
GRAPHIC_DARK_TEXT_COLOR = "#101215"
GRAPHIC_LIGHT_TEXT_COLOR = "#ffffff"

# percentage of the light kept by the colors of a theme during the night
GRAPHIC_NIGHT_BRIGHTNESS = 55

# colors which must be read on another color of the theme: (color of the text, color behind it, minimum contrast)
GRAPHIC_READABLE_COLORS = [
    ("text", "background", GRAPHIC_TEXT_CONTRAST),
    ("text", "card", GRAPHIC_TEXT_CONTRAST),
    ("text", "secondCard", GRAPHIC_TEXT_CONTRAST),
    ("accentText", "accent", GRAPHIC_QUIET_TEXT_CONTRAST),
    ("quietText", "background", GRAPHIC_QUIET_TEXT_CONTRAST),
    ("quietText", "card", GRAPHIC_QUIET_TEXT_CONTRAST)
]

# reasons of a failure, written in the subEvent of the errors
GRAPHIC_THEME_ALREADY_EXISTS = "name already used"
GRAPHIC_THEME_NOT_CONFORM = "theme not conform"
GRAPHIC_THEME_NOT_SAVED = "theme not saved"
GRAPHIC_THEME_PROTECTED = "theme of senna or of a mod"
GRAPHIC_THEME_TOO_MANY = "too many themes"
