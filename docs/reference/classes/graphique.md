# Référence : Interface graphique et tactile

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`GraphicTheme`](#graphictheme) · [`QtTool`](#qttool) · [`TouchTool`](#touchtool)

## GraphicTheme

Fichier : [`classes/graphics/graphicTheme.py`](../../../classes/graphics/graphicTheme.py) · Hérite de : `MainClass`

```text
class which describes the appearance of the windows of senna: colors, fonts, sizes and decorations:

    example of use:
        theme = GraphicTheme()
        theme.get_color("accent") -> "#ff8a3d"

    the user changes the appearance without code: a json file which only contains the values to change
        {"themeColors": {"accent": "#2fd6f7"}, "themeSizes": {"radius": 5}}

        theme = GraphicTheme(readOnly=False)
        theme.load_theme("myTheme.json")

    a mod changes the basic values: its class is a daughter with the same name
        from classes.graphics.graphicTheme import GraphicTheme as SennaGraphicTheme

        class GraphicTheme(SennaGraphicTheme):
            @staticmethod
            def get_basic_colors():
                return {**SennaGraphicTheme.get_basic_colors(), "accent": "#2fd6f7"}

        in on_enable: self.register_class(GraphicTheme, replaceClass=True)
```

**Paramètres de création ajoutés par cette classe**

- `themeName: str = None`
- `themeColors: dict = None`
- `themeFonts: dict = None`
- `themeSizes: dict = None`
- `themeOptions: dict = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `themeName` | oui | name of the theme (str) |
| `themeColors` | oui | colors of the theme (dict ({name: "#rrggbb"})) |
| `themeFonts` | oui | fonts of the theme, by order of preference (dict ({name: list of str})) |
| `themeSizes` | oui | sizes of the theme, in pixels (dict ({name: number})) |
| `themeOptions` | oui | decorations of the theme (dict ({name: bool})) |

**Méthodes ajoutées par cette classe**

#### `get_basic_name` *(statique)*

```python
get_basic_name()
```

```text
get the name of the theme if nothing is given to the __init__: a mod can write it again in its daughter
```

Renvoie : str

#### `get_basic_colors` *(statique)*

```python
get_basic_colors()
```

```text
get the colors which are not given to the __init__: a mod can write it again in its daughter
```

Renvoie : dict

#### `get_basic_fonts` *(statique)*

```python
get_basic_fonts()
```

```text
get the fonts which are not given to the __init__: a mod can write it again in its daughter
```

Renvoie : dict

#### `get_basic_sizes` *(statique)*

```python
get_basic_sizes()
```

```text
get the sizes which are not given to the __init__: a mod can write it again in its daughter
```

Renvoie : dict

#### `get_basic_options` *(statique)*

```python
get_basic_options()
```

```text
get the decorations which are not given to the __init__: a mod can write it again in its daughter
```

Renvoie : dict

#### `get_color`

```python
get_color(name: str)
```

```text
get a color of the theme (example: "accent")
```

Renvoie : str (color of the text if the name is unknown: the element stays visible)

#### `get_level_color`

```python
get_level_color(percentage)
```

```text
get the color of a usage: normal, then warning, then error (see GRAPHIC_WARNING_PERCENTAGE)
```

Renvoie : str

#### `get_font_families`

```python
get_font_families(name: str = 'text')
```

```text
get the fonts of the theme, by order of preference (example: "title")
```

Renvoie : list (fonts of the text if the name is unknown)

#### `get_size`

```python
get_size(name: str)
```

```text
get a size of the theme, in pixels (example: "radius")
```

Renvoie : int or float (0 if the name is unknown)

#### `is_option_enabled`

```python
is_option_enabled(name: str)
```

```text
know if a decoration is asked by the theme (example: "shadow")
```

Renvoie : bool (False if the name is unknown)

#### `save_theme`

```python
save_theme(filePath: str)
```

```text
write the theme in a json file, easy to modify by the user
```

Renvoie : bool

#### `load_theme`

```python
load_theme(filePath: str)
```

```text
read the theme in a json file: the values which are not in the file do not change
(the class does not change if a value of the file is bad)
```

Renvoie : bool (False if the class is locked, if the file is not found or if a value is not conform)

#### `get_theme_values`

```python
get_theme_values()
```

```text
get only the values of the theme, without the informations of the class
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## QtTool

Fichier : [`classes/tools/qtTools/qtTool.py`](../../../classes/tools/qtTools/qtTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a qt tool: the only class of senna which speaks to Qt, the library which draws the windows:

    example of use:
        def draw(painter, width, height):
            QtTool.draw_rectangle(painter, (0, 0, width, height), "#0b0c0f")
            QtTool.draw_text(painter, (0, 0, width, height), "hello", "#ffffff", size=30, alignment="center")

        QtTool.create_application("my program")
        window = QtTool.create_window("my window", drawMethod=draw)
        QtTool.show_widget(window)
        QtTool.run_application()

    common values:
        area: place of a drawing in its widget, in pixels (tuple: (left, top, width, height))
        color: text with a # and 6 hexadecimal characters: red, green, blue (example: "#ff8a3d")
        opacity: from 0 (invisible) to 100 (nothing is visible behind)
        painter: pencil given by Qt to the drawMethod, it can not be used after the end of the drawMethod

    rules:
        - only the main thread of the program can use the windows: another thread uses call_in_window
        - the methods given to the tool (drawMethod, gestureMethod...) can raise an error: the window continues, and the error is given to the method chosen with set_error_method
        - without Qt or without screen, the methods return their failure value (None, False...): senna continues
```

**Méthodes ajoutées par cette classe**

#### `is_qt_installed` *(statique)*

```python
is_qt_installed()
```

```text
know if Qt (PySide6) is installed on the computer
```

Renvoie : bool

#### `is_screen_available` *(statique)*

```python
is_screen_available()
```

```text
know if the program can open a window: on Linux, a program started by SSH has no screen
```

Renvoie : bool

#### `is_application_created` *(statique)*

```python
is_application_created()
```

```text
know if create_application was called in this program
```

Renvoie : bool

#### `is_window_thread` *(statique)*

```python
is_window_thread()
```

```text
know if the current thread can use the windows: only the one which called create_application can do it
```

Renvoie : bool

#### `is_touch_screen_available` *(statique)*

```python
is_touch_screen_available()
```

```text
know if the computer has a touch screen
```

Renvoie : bool

#### `get_qt_version` *(statique)*

```python
get_qt_version()
```

```text
get the version of Qt (PySide6)
```

Renvoie : str ("" if Qt is not installed)

#### `get_screen_size` *(statique)*

```python
get_screen_size()
```

```text
get the size of the main screen, without the bar of the system
```

Renvoie : tuple ((width, height), (0, 0) if there is no application)

#### `get_widget_size` *(statique)*

```python
get_widget_size(widget)
```

```text
get the size of a widget
```

Renvoie : tuple ((width, height), (0, 0) if the widget is not conform)

#### `get_font_family` *(statique)*

```python
get_font_family(families: list)
```

```text
get the first font of a list which exists on the computer: the fonts are not the same on Windows, Linux and macOS
```

Renvoie : str ("" if none is found: Qt then uses the font of the computer)

#### `get_font` *(statique)*

```python
get_font(size, families: list = None, isBold: bool = False)
```

```text
create a font, its size is in pixels: a text keeps the same place on all the screens
```

Renvoie : QFont (None if there is no application or if a value is not conform)

#### `get_text_size` *(statique)*

```python
get_text_size(text: str, size, families: list = None, isBold: bool = False)
```

```text
get the place taken by a text on one line, before drawing it
```

Renvoie : tuple ((width, height), (0, 0) if the text can not be measured)

#### `get_color` *(statique)*

```python
get_color(color: str, opacity=100)
```

```text
method used by the draw methods for create a color of Qt
```

Renvoie : QColor (None if a value is not conform)

#### `set_error_method` *(statique)*

```python
set_error_method(errorMethod)
```

```text
choose the method which receives the errors of the methods given to the tool (example: write it in a log)
(it receives the error; None: the errors are written in the terminal)
```

Renvoie : bool (False if the value is not a method)

#### `execute_method` *(statique)*

```python
execute_method(method, *values)
```

```text
method used by the tool for call a method given by the program: an error never stops the window
(None is accepted: nothing is called)
```

Renvoie : bool (False if the method raised an error)

#### `create_application` *(statique)*

```python
create_application(applicationName: str = 'senna')
```

```text
prepare Qt, before the creation of the first window: call it in the main thread of the program
(only one application can exist in a program: the next calls give True and change nothing)
```

Renvoie : bool (False if Qt is not installed, if there is no screen, or if it is not the main thread)

#### `run_application` *(statique)*

```python
run_application()
```

```text
show the windows until stop_application, or until the last window is closed: the program waits here
```

Renvoie : int (code given to stop\_application, 0 by default, GRAPHIC\_FAILURE\_CODE if there is no application)

#### `stop_application` *(statique)*

```python
stop_application(exitCode: int = 0)
```

```text
end run_application, any thread can use it
```

Renvoie : bool (False if there is no application)

#### `refresh_application` *(statique)*

```python
refresh_application()
```

```text
let the windows work once, during a long work of the main thread
(a long work must rather be done in another thread, which uses call_in_window)
```

Renvoie : bool

#### `call_in_window` *(statique)*

```python
call_in_window(method, *values)
```

```text
ask to the main thread to call a method: the other threads must use it for change a window
(the method is called a little later: its result is not given)
```

Renvoie : bool (False if there is no application or if the value is not a method)

#### `start_timer` *(statique)*

```python
start_timer(method, interval, isRepeated: bool = True)
```

```text
call a method later, again and again until stop_timer, or only one time with isRepeated=False
(interval: in seconds)
```

Renvoie : QTimer (None if the timer can not be started, keep it: the timer stops when nobody uses it)

#### `stop_timer` *(statique)*

```python
stop_timer(timer)
```

```text
stop a timer created by start_timer
```

Renvoie : bool (False if the value is not a timer)

#### `create_widget` *(statique)*

```python
create_widget(parent=None, drawMethod=None, closeMethod=None)
```

```text
create an empty widget
    - parent: widget which contains the new one (None: the widget is a window)
    - drawMethod: method called each time the widget must be drawn, it receives (painter, width, height)
    - closeMethod: method called when the user closes the window
```

Renvoie : QtDrawnWidget (None if the widget can not be created)

#### `create_window` *(statique)*

```python
create_window(title: str, width: int = 1280, height: int = 800, drawMethod=None, closeMethod=None)
```

```text
create a window, never bigger than the screen: show_widget shows it
```

Renvoie : QtDrawnWidget (None if the window can not be created)

#### `show_widget` *(statique)*

```python
show_widget(widget, isFullScreen: bool = False)
```

```text
show a widget or a window, on all the screen with isFullScreen=True (example: a tablet on a wall)
```

Renvoie : bool

#### `hide_widget` *(statique)*

```python
hide_widget(widget)
```

```text
hide a widget, show_widget shows it again
```

Renvoie : bool

#### `close_widget` *(statique)*

```python
close_widget(widget)
```

```text
close a window, like the user does
```

Renvoie : bool

#### `place_widget` *(statique)*

```python
place_widget(widget, area: tuple)
```

```text
place a widget in its parent, or a window on the screen
```

Renvoie : bool

#### `redraw_widget` *(statique)*

```python
redraw_widget(widget)
```

```text
ask a new drawing of a widget, when a value changed: Qt calls the drawMethod a little later
```

Renvoie : bool

#### `save_widget_picture` *(statique)*

```python
save_widget_picture(widget, filePath: str)
```

```text
save a picture of a widget in a file (.png, .jpg), its folder must exist
```

Renvoie : bool

#### `listen_touch` *(statique)*

```python
listen_touch(widget, gestureMethod)
```

```text
receive the gestures of the finger, or of the mouse, on a widget (see the touch values of globalValues.py)
(gestureMethod receives the name of the gesture and its point: ("tap", (x, y)), its order is: press, drag..., gesture, release)
```

Renvoie : bool

#### `stop_listen_touch` *(statique)*

```python
stop_listen_touch(widget)
```

```text
stop receiving the gestures of a widget
```

Renvoie : bool (False if the widget was not listened)

#### `enable_touch_scroll` *(statique)*

```python
enable_touch_scroll(widget)
```

```text
scroll the content of a scroll area with the finger, like on a phone
```

Renvoie : bool

#### `draw_rectangle` *(statique)*

```python
draw_rectangle(painter, area: tuple, color: str, secondColor: str = '', radius=0, opacity=100, borderColor: str = '', borderWidth=1)
```

```text
draw a full rectangle
    - secondColor: the color changes softly from color (top) to secondColor (bottom)
    - radius: size of the rounded corners
```

Renvoie : bool

#### `draw_shadow` *(statique)*

```python
draw_shadow(painter, area: tuple, radius=0, size=10)
```

```text
draw a soft shadow around an area, before drawing the area
(it is heavy: draw it in a picture, see create_picture)
```

Renvoie : bool

#### `draw_light` *(statique)*

```python
draw_light(painter, area: tuple, color: str, opacity=25, radius=0)
```

```text
draw a light in the center of an area, it disappears softly before the borders
```

Renvoie : bool

#### `draw_text` *(statique)*

```python
draw_text(painter, area: tuple, text: str, color: str, size=14, families: list = None, isBold: bool = False, alignment: str = 'left', opacity=100)
```

```text
draw a text on one line, in the middle of the height of an area: a too long text ends with "..."
(alignment: left, center or right)
```

Renvoie : bool

#### `draw_line` *(statique)*

```python
draw_line(painter, points: list, color: str, width=1, opacity=100)
```

```text
draw a line which goes through several points: [(x, y), (x, y)...]
```

Renvoie : bool

#### `draw_circle` *(statique)*

```python
draw_circle(painter, center: tuple, radius, color: str, opacity=100)
```

```text
draw a full circle
```

Renvoie : bool

#### `draw_arc` *(statique)*

```python
draw_arc(painter, area: tuple, color: str, percentage=100, width=10, angle=270, opacity=100)
```

```text
draw the line of a round gauge, open at the bottom
    - percentage: part of the line which is drawn, from the left
    - angle: size of the complete line in degrees (360: complete circle)
```

Renvoie : bool

#### `create_picture` *(statique)*

```python
create_picture(width, height, drawMethod, pixelRatio=1)
```

```text
draw in memory: a heavy drawing is done one time, then draw_picture shows it quickly
(pixelRatio: 2 for a very precise screen; drawMethod receives (painter, width, height))
```

Renvoie : QPixmap (None if the picture can not be created or if the drawMethod raised an error)

#### `load_picture` *(statique)*

```python
load_picture(filePath: str)
```

```text
read a picture in a file (.png, .jpg...)
```

Renvoie : QPixmap (None if the file is not found or is not a picture)

#### `draw_picture` *(statique)*

```python
draw_picture(painter, area: tuple, picture, opacity=100)
```

```text
draw a picture given by create_picture or load_picture, stretched to the size of the area
```

Renvoie : bool

## TouchTool

Fichier : [`classes/tools/touchTools/touchTool.py`](../../../classes/tools/touchTools/touchTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a touch tool: it recognizes the gestures of a finger on a touch screen:

    example of use:
        TouchTool.get_gesture((10, 10), (12, 11), 0.1) -> "tap"
        TouchTool.get_gesture((10, 10), (200, 15), 0.2) -> "swipeRight"

    gestures (see the touch values of globalValues.py):
        tap: short touch, without movement
        longPress: long touch, without movement
        swipeLeft, swipeRight, swipeUp, swipeDown: quick movement in a direction
        drag: slow movement (example: move an icon)

    a point is (x, y) in pixels, y goes to the bottom
    (the tool only calculates: QtTool listens the screen, see listen_touch)
```

**Méthodes ajoutées par cette classe**

#### `get_distance` *(statique)*

```python
get_distance(startPoint: tuple, endPoint: tuple)
```

```text
get the distance between two points, in pixels
```

Renvoie : float (-1.0 if a point is not conform)

#### `get_direction` *(statique)*

```python
get_direction(startPoint: tuple, endPoint: tuple)
```

```text
get the main direction of a movement
```

Renvoie : str (left, right, up or down, "" if the finger did not move or if a point is not conform)

#### `get_gesture` *(statique)*

```python
get_gesture(startPoint: tuple, endPoint: tuple, duration)
```

```text
recognize a gesture, when the finger leaves the screen
(duration: time between the start and the end of the touch, in seconds)
```

Renvoie : str ("" if a value is not conform)

#### `is_movement` *(statique)*

```python
is_movement(startPoint: tuple, endPoint: tuple)
```

```text
know if the finger really moved: a finger always trembles a little
```

Renvoie : bool

#### `is_swipe` *(statique)*

```python
is_swipe(startPoint: tuple, endPoint: tuple, duration)
```

```text
know if a movement is quick and long enough for be a swipe (example: change of page)
```

Renvoie : bool

#### `is_point_in_area` *(statique)*

```python
is_point_in_area(point: tuple, area: tuple)
```

```text
know if a point is in an area: (left, top, width, height)
```

Renvoie : bool
