"""touch values"""
# distance in pixels from which a finger moves: under it, the finger only trembles
TOUCH_MOVEMENT_DISTANCE = 12

# duration in seconds of a long press
TOUCH_LONG_PRESS_DURATION = 0.6

# a swipe is a movement at least this long (in pixels), done in at most this duration (in seconds)
TOUCH_SWIPE_DISTANCE = 60
TOUCH_SWIPE_DURATION = 0.4

# minimum width and height of an element for be touched easily with a finger, in pixels
MINIMUM_TOUCH_SIZE = 44

# gestures given to the elements: the finger arrives, moves, leaves, and the recognized gestures
TOUCH_PRESS = "press"
TOUCH_DRAG = "drag"
TOUCH_RELEASE = "release"
TOUCH_TAP = "tap"
TOUCH_LONG_PRESS = "longPress"
TOUCH_SWIPES = {"left": "swipeLeft", "right": "swipeRight", "up": "swipeUp", "down": "swipeDown"}

# touch interrupted: the finger is used for something else (example: the browser of a visitor scrolls the page), it is given only by QtTool.give_touch
TOUCH_CANCEL = "cancel"
