"""keyboard values (keyboard drawn on a touch screen)"""
# when the keyboard appears: alone if the user has no real keyboard (auto), at each field, or never
KEYBOARD_MODE_AUTO = "auto"
KEYBOARD_MODE_ALWAYS = "always"
KEYBOARD_MODE_NEVER = "never"
KEYBOARD_MODES = [KEYBOARD_MODE_AUTO, KEYBOARD_MODE_ALWAYS, KEYBOARD_MODE_NEVER]

# keys which write nothing: each one does a work
KEYBOARD_KEY_SHIFT = "shift"
KEYBOARD_KEY_ERASE = "erase"
KEYBOARD_KEY_RETURN = "return"
KEYBOARD_KEY_HIDE = "hide"
KEYBOARD_KEY_SPACE = "space"
KEYBOARD_ACTIONS = [KEYBOARD_KEY_SHIFT, KEYBOARD_KEY_ERASE, KEYBOARD_KEY_RETURN, KEYBOARD_KEY_HIDE, KEYBOARD_KEY_SPACE]

# pages of a keyboard: a key with the name of a page shows it
KEYBOARD_PAGE_LETTERS = "letters"
KEYBOARD_PAGE_SYMBOLS = "symbols"
KEYBOARD_PAGE_NUMBERS = "numbers"
KEYBOARD_PAGES = [KEYBOARD_PAGE_LETTERS, KEYBOARD_PAGE_SYMBOLS, KEYBOARD_PAGE_NUMBERS]

# last row of the letters, and the pages shared by all the keyboards: each row is a list of keys
KEYBOARD_LAST_ROW = [KEYBOARD_PAGE_SYMBOLS, KEYBOARD_KEY_HIDE, ",", KEYBOARD_KEY_SPACE, ".", "-", KEYBOARD_KEY_RETURN]
KEYBOARD_SYMBOLS_ROWS = [
    ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    ["é", "è", "à", "ç", "ù", "@", "#", "&", "_", "*"],
    ["\"", "'", "(", ")", "[", "]", "{", "}", "<", ">"],
    ["!", "?", ":", ";", "+", "=", "/", "\\", "%", KEYBOARD_KEY_ERASE],
    [KEYBOARD_PAGE_LETTERS, KEYBOARD_KEY_HIDE, "€", KEYBOARD_KEY_SPACE, "$", "|", KEYBOARD_KEY_RETURN]
]
KEYBOARD_NUMBERS_ROWS = [
    ["1", "2", "3", KEYBOARD_KEY_ERASE],
    ["4", "5", "6", "-"],
    ["7", "8", "9", "."],
    [KEYBOARD_PAGE_LETTERS, "0", KEYBOARD_KEY_HIDE, KEYBOARD_KEY_RETURN]
]

# keyboards of senna: a mod or a program can add its own with KeyboardTool.add_layout
KEYBOARD_LAYOUTS = {
    "azerty": {
        KEYBOARD_PAGE_LETTERS: [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
            ["a", "z", "e", "r", "t", "y", "u", "i", "o", "p"],
            ["q", "s", "d", "f", "g", "h", "j", "k", "l", "m"],
            [KEYBOARD_KEY_SHIFT, "w", "x", "c", "v", "b", "n", "'", KEYBOARD_KEY_ERASE],
            KEYBOARD_LAST_ROW
        ],
        KEYBOARD_PAGE_SYMBOLS: KEYBOARD_SYMBOLS_ROWS,
        KEYBOARD_PAGE_NUMBERS: KEYBOARD_NUMBERS_ROWS
    },
    "qwerty": {
        KEYBOARD_PAGE_LETTERS: [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
            ["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"],
            ["a", "s", "d", "f", "g", "h", "j", "k", "l", "'"],
            [KEYBOARD_KEY_SHIFT, "z", "x", "c", "v", "b", "n", "m", KEYBOARD_KEY_ERASE],
            KEYBOARD_LAST_ROW
        ],
        KEYBOARD_PAGE_SYMBOLS: KEYBOARD_SYMBOLS_ROWS,
        KEYBOARD_PAGE_NUMBERS: KEYBOARD_NUMBERS_ROWS
    },
    "qwertz": {
        KEYBOARD_PAGE_LETTERS: [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "ß"],
            ["q", "w", "e", "r", "t", "z", "u", "i", "o", "p", "ü"],
            ["a", "s", "d", "f", "g", "h", "j", "k", "l", "ö", "ä"],
            [KEYBOARD_KEY_SHIFT, "y", "x", "c", "v", "b", "n", "m", "'", KEYBOARD_KEY_ERASE],
            KEYBOARD_LAST_ROW
        ],
        KEYBOARD_PAGE_SYMBOLS: KEYBOARD_SYMBOLS_ROWS,
        KEYBOARD_PAGE_NUMBERS: KEYBOARD_NUMBERS_ROWS
    }
}

# keyboard used for each language, the other languages use the last one
KEYBOARD_LANGUAGES = {"fr": "azerty", "de": "qwertz", "en": "qwerty"}
KEYBOARD_BASIC_LAYOUT = "qwerty"

# characters shown when the finger stays on a key
KEYBOARD_ACCENTS = {
    "a": ["à", "â", "ä", "á", "ã", "å", "æ"],
    "c": ["ç"],
    "e": ["é", "è", "ê", "ë"],
    "i": ["î", "ï", "í", "ì"],
    "n": ["ñ"],
    "o": ["ô", "ö", "ó", "ò", "õ", "ø", "œ"],
    "s": ["ß"],
    "u": ["ù", "û", "ü", "ú"],
    "y": ["ÿ", "ý"],
    "'": ["’", "\"", "«", "»"],
    ".": ["…", ":", ";", "!", "?"],
    "-": ["_", "–", "+", "/"],
    "$": ["€", "£", "¥"]
}

# texts and icons of the keys which write nothing, and width of a key compared to a letter
KEYBOARD_KEYS_TEXTS = {KEYBOARD_KEY_SPACE: "espace", KEYBOARD_KEY_RETURN: "OK", KEYBOARD_PAGE_LETTERS: "abc", KEYBOARD_PAGE_SYMBOLS: "#+=", KEYBOARD_PAGE_NUMBERS: "123"}
KEYBOARD_KEYS_ICONS = {KEYBOARD_KEY_SHIFT: "arrow-big-up", KEYBOARD_KEY_ERASE: "delete", KEYBOARD_KEY_HIDE: "chevron-down"}
KEYBOARD_KEYS_WIDTHS = {KEYBOARD_KEY_SPACE: 4, KEYBOARD_KEY_SHIFT: 1.5, KEYBOARD_KEY_ERASE: 1.5, KEYBOARD_KEY_RETURN: 2, KEYBOARD_PAGE_LETTERS: 1.5, KEYBOARD_PAGE_SYMBOLS: 1.5}

# limits of a keyboard: rows of a page, keys of a row, characters written by a key, letters of its name
MAX_KEYBOARD_ROWS = 8
MAX_KEYBOARD_KEYS = 20
MAX_KEYBOARD_KEY_LENGTH = 20
MAX_KEYBOARD_NAME_LENGTH = 50

# rows of a PIN pad
PIN_PAD_ROWS = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], [KEYBOARD_KEY_ERASE, "0", KEYBOARD_KEY_RETURN]]

# sizes in pixels: height of a row, space between two keys, biggest width of the keys; and biggest part of the height of the window (0 to 1)
KEYBOARD_ROW_HEIGHT = 54
KEYBOARD_KEY_SPACE_SIZE = 6
KEYBOARD_MAXIMUM_WIDTH = 1000
KEYBOARD_MAXIMUM_HEIGHT = 0.55

# seconds between two characters erased when the finger stays on the key, and between two touches of the shift key which keep the capital letters
KEYBOARD_ERASE_INTERVAL = 0.08
KEYBOARD_SHIFT_DOUBLE_TOUCH = 0.4

# space in pixels kept between the field and the keyboard
KEYBOARD_FIELD_MARGIN = 12

# arrows of a real keyboard, given to the window: see set_arrow_method of the GraphicWindow
ARROW_LEFT = "left"
ARROW_RIGHT = "right"
ARROW_UP = "up"
ARROW_DOWN = "down"
ARROWS = [ARROW_LEFT, ARROW_RIGHT, ARROW_UP, ARROW_DOWN]
