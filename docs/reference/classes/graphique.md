# Référence : Interface graphique et tactile

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`GraphicElement`](#graphicelement) · [`GraphicTheme`](#graphictheme) · [`GraphicContainer`](#graphiccontainer) · [`GraphicDisplay`](#graphicdisplay) · [`GraphicInput`](#graphicinput) · [`GraphicPart`](#graphicpart) · [`GraphicThemeManager`](#graphicthememanager) · [`GraphicThemeTool`](#graphicthemetool) · [`KeyboardTool`](#keyboardtool) · [`PictureTool`](#picturetool) · [`QtTool`](#qttool) · [`TouchTool`](#touchtool) · [`ArcPart`](#arcpart) · [`BackgroundPart`](#backgroundpart) · [`Banner`](#banner) · [`Button`](#button) · [`CalendarInput`](#calendarinput) · [`Card`](#card) · [`ChoiceInput`](#choiceinput) · [`CirclePart`](#circlepart) · [`ColorPicker`](#colorpicker) · [`ColorWheelPart`](#colorwheelpart) · [`Curve`](#curve) · [`CurvePart`](#curvepart) · [`Gauge`](#gauge) · [`GraphicWindow`](#graphicwindow) · [`HomeAutomationDeviceValueEditor`](#homeautomationdevicevalueeditor) · [`Label`](#label) · [`LockScreen`](#lockscreen) · [`PinPad`](#pinpad) · [`SideBar`](#sidebar) · [`SideBarHandle`](#sidebarhandle) · [`Slider`](#slider) · [`StatusLight`](#statuslight) · [`TextInput`](#textinput) · [`TextPart`](#textpart) · [`TopPanel`](#toppanel) · [`TopPanelHandle`](#toppanelhandle) · [`VirtualKeyboard`](#virtualkeyboard) · [`WindowCard`](#windowcard) · [`AlertBanner`](#alertbanner) · [`ApplicationWidget`](#applicationwidget) · [`BarGauge`](#bargauge) · [`BorderPart`](#borderpart) · [`ColorLinePart`](#colorlinepart) · [`ElementGrid`](#elementgrid) · [`IconButton`](#iconbutton) · [`IconPart`](#iconpart) · [`LightPart`](#lightpart) · [`MultipleChoiceInput`](#multiplechoiceinput) · [`NumberInput`](#numberinput) · [`PagedWindow`](#pagedwindow) · [`PasswordInput`](#passwordinput) · [`RoundGauge`](#roundgauge) · [`ShadowPart`](#shadowpart) · [`SwitchButton`](#switchbutton) · [`TaskBar`](#taskbar) · [`HomeAutomationDeviceEditor`](#homeautomationdeviceeditor) · [`KeyboardKey`](#keyboardkey) · [`MeasureHistoryCard`](#measurehistorycard) · [`ScenarioActionsEditor`](#scenarioactionseditor) · [`TaskBarButton`](#taskbarbutton) · [`TaskBarWindow`](#taskbarwindow)

## GraphicElement

Fichier : [`classes/graphics/elements/graphicElement.py`](../../../classes/graphics/elements/graphicElement.py) · Hérite de : `MainClass`

```text
class mother of all the graphic elements of senna: buttons, gauges, cards... and the parts which compose them:

    example of use:
        button = Button(elementName="light", inputText="Light", elementArea=[10, 10, 150, 50], readOnly=False)
        button.set_change_method(lambda name: print(name, "is touched"))
        button.create_widget(window)

    families:
        GraphicPart: the parts of an element (text, icon, background, border...)
        GraphicInput: what the user touches or fills (Button, Slider, TextInput...)
        GraphicDisplay: what shows an information (Label, Banner, Gauge...)
        GraphicContainer: what contains other elements (Card...)

    each element is composed of parts, created by their name: a mod which replaces the class BorderPart changes the border of all the elements

    all the elements of a program have the same theme and the same registry of classes, see set_graphic_theme and set_class_registry

    the attributes describe the element: it can be saved, sent to another program with to_dict, and drawn there with another theme
    (the methods given by the program and the widget of Qt are never saved)
```

**Paramètres de création ajoutés par cette classe**

- `elementName: str = ''`
- `elementArea: list = None`
- `elementColumns: int = 1`
- `elementRows: int = 1`
- `elementIsVisible: bool = True`
- `elementIsEnabled: bool = True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `elementName` | oui | name of the element, unique in its container (str) |
| `elementArea` | oui | place of the element in its container, in pixels: \[left, top, width, height\] (list) |
| `elementColumns` | oui | number of columns taken by the element in a container with columns (int) |
| `elementRows` | oui | number of rows taken by the element in a container with columns (int) |
| `elementIsVisible` | oui | allow to know if the element is drawn (bool) |
| `elementIsEnabled` | oui | allow to know if the user can touch the element, a disabled element is paler (bool) |

**Méthodes ajoutées par cette classe**

#### `get_gestures` *(statique)*

```python
get_gestures()
```

```text
get the names of all the gestures
```

Renvoie : list of str

#### `set_graphic_theme` *(statique)*

```python
set_graphic_theme(theme: GraphicTheme)
```

```text
choose the theme of all the elements of the program, before their creation
(an element already shown takes it at its next drawing, see redraw)
```

Renvoie : bool (False if the value is not a theme)

#### `get_graphic_theme` *(statique)*

```python
get_graphic_theme()
```

```text
get the theme of the program: if nothing was chosen, it is created with the registry (a mod can replace it)
```

Renvoie : GraphicTheme

#### `set_display_scale` *(statique)*

```python
set_display_scale(width, height)
```

```text
calculate the size of the letters, margins... from the size of the window: bigger on a big screen, smaller on a small one
(it stays between two limits: the texts can always be read, see GRAPHIC_MINIMUM_SCALE and GRAPHIC_MAXIMUM_SCALE)
```

Renvoie : bool (True if the scale is different)

#### `scale` *(statique)*

```python
scale(size)
```

```text
adapt a size to the size of the window
```

Renvoie : float (in pixels)

#### `get_theme_size` *(statique)*

```python
get_theme_size(name: str)
```

```text
get a size of the theme, adapted to the size of the window
```

Renvoie : float (in pixels)

#### `get_icon_path` *(statique)*

```python
get_icon_path(iconName: str)
```

```text
get the picture of an icon of senna from its name, to give to an element which accepts a picture (example: IconButton)

    example:
        IconButton(buttonPicturePath=GraphicElement.get_icon_path("house"))
```

Renvoie : str ("" if the icon does not exist)

#### `set_class_registry` *(statique)*

```python
set_class_registry(classRegistry: ClassRegistry)
```

```text
give to the elements the registry of the program, which contains the classes of the mods
```

Renvoie : bool (False if the value is not a registry)

#### `get_class_registry` *(statique)*

```python
get_class_registry()
```

```text
get the registry of the program, a new one is created if nothing was given
```

Renvoie : ClassRegistry

#### `get_element_class` *(statique)*

```python
get_element_class(className: str)
```

```text
get the class of an element from its name, replaced or not by a mod
```

Renvoie : class (KeyError if it is not the name of a graphic element: it is an error of the program)

#### `create_parts`

```python
create_parts()
```

```text
create the parts of the element with add_part, written again by the daughters
```

Renvoie : None

#### `place_parts`

```python
place_parts(width, height)
```

```text
place the parts and give them their values before each drawing, written again by the daughters
```

Renvoie : None

#### `add_part`

```python
add_part(name: str, className: str, **values)
```

```text
create a part from the name of its class: the parts are drawn in the order of their creation
```

Renvoie : GraphicPart

#### `get_parts`

```python
get_parts()
```

```text
get the parts of the element, they are created at the first call
```

Renvoie : dict ({name: GraphicPart})

#### `get_part`

```python
get_part(name: str)
```

```text
get a part of the element (example: "text")
```

Renvoie : GraphicPart (None if the name is unknown)

#### `draw`

```python
draw(painter, width, height)
```

```text
method called by Qt when the element must be drawn
(a disabled element, or an element which keeps its picture, is first drawn in memory)
(an element drawn two times without any change is also kept in memory: a page which slides stays smooth on a small computer)
```

Renvoie : None

#### `draw_parts`

```python
draw_parts(painter, width, height)
```

```text
draw all the visible parts of the element
```

Renvoie : None

#### `redraw`

```python
redraw()
```

```text
ask a new drawing, called at each modification of the element: any thread can use it
```

Renvoie : bool (False if the element has no widget)

#### `create_widget`

```python
create_widget(parentWidget=None)
```

```text
show the element in a widget of Qt, in the main thread of the program
(parentWidget: widget of the window or of the container)
```

Renvoie : QtDrawnWidget (None if the widget can not be created)

#### `build_widget`

```python
build_widget(parentWidget=None)
```

```text
method used by create_widget for create the widget of Qt, at the place of the element
```

Renvoie : QtDrawnWidget (None if the widget can not be created)

#### `get_widget`

```python
get_widget()
```

```text
get the widget created by create_widget
```

Renvoie : QtDrawnWidget (None if the element is not shown)

#### `remove_widget`

```python
remove_widget()
```

```text
remove the element from the window, create_widget can show it again
```

Renvoie : bool (False if the element has no widget)

#### `update_widget`

```python
update_widget()
```

```text
give to the widget the new values of the element: any thread can use it
```

Renvoie : None

#### `place`

```python
place(area: list)
```

```text
place the element in its container, its widget moves too
```

Renvoie : bool (False if the class is locked or if the area is not conform)

#### `get_rows_count`

```python
get_rows_count(width, rowHeight)
```

```text
method used by a container for know how many rows the element needs, written again by an element whose height depends on its width
(width, rowHeight: in pixels, rowHeight is 0 if the rows have no minimum height)
```

Renvoie : int

#### `move_widget`

```python
move_widget(area: tuple)
```

```text
method used by a container with columns for move the widget: elementArea does not change, the description of the element stays the same on all the screens
```

Renvoie : bool (False if the element has no widget)

#### `set_gesture_method`

```python
set_gesture_method(gesture: str, method)
```

```text
choose the method called when the user does a gesture on the element, it receives the element
(gesture: see the touch values of globalValues; None in place of the method: nothing is called)
```

Renvoie : bool (False if the gesture is unknown or if the value is not a method)

#### `receive_gesture`

```python
receive_gesture(gesture: str, point: tuple)
```

```text
method called by QtTool at each gesture: the element reacts, then the method of the program is called
```

Renvoie : bool (False if the element can not be touched)

#### `on_press`

```python
on_press(point: tuple)
```

```text
method called when the finger arrives on the element
```

Renvoie : None

#### `on_drag`

```python
on_drag(point: tuple)
```

```text
method called at each movement of the finger
```

Renvoie : None

#### `on_release`

```python
on_release(point: tuple)
```

```text
method called when the finger leaves the element
```

Renvoie : None

#### `on_tap`

```python
on_tap(point: tuple)
```

```text
method called after a short touch
```

Renvoie : None

#### `on_long_press`

```python
on_long_press(point: tuple)
```

```text
method called during a long touch
```

Renvoie : None

#### `on_swipe`

```python
on_swipe(gesture: str)
```

```text
method called after a quick movement (gesture: "swipeLeft", "swipeRight", "swipeUp" or "swipeDown")
```

Renvoie : None

#### `on_resize`

```python
on_resize(width, height)
```

```text
method called when the size of the widget changes
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `update_update_informations`, `update`, `to_dict`, `from_dict`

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
| `themeAccent` | non | main color of the theme, the color "accent" of themeColors (str) |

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

## GraphicContainer

Fichier : [`classes/graphics/elements/containers/graphicContainer.py`](../../../classes/graphics/elements/containers/graphicContainer.py) · Hérite de : `GraphicElement`

```text
element which contains other elements:

    example of use:
        container = GraphicContainer(containerColumns=2, readOnly=False)
        container.add_element(Button(elementName="open", inputText="Open", readOnly=False))
        container.create_widget(window)

    places of the elements:
        containerColumns=0: each element is at its own elementArea
        containerColumns=3: the elements fill 3 columns, from the left to the right (see elementColumns and elementRows for a bigger element)

    the elements are saved with the container: to_dict describes all its content
```

**Paramètres de création ajoutés par cette classe**

- `containerColumns: int = 0`
- `containerSpacing: int = 12`
- `containerColumnWidth: int = 0`
- `containerRowHeight: int = 0`
- `containerMaximumRowHeight: int = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `containerColumns` | oui | number of columns, 0 if the elements choose their own place (int) |
| `containerSpacing` | oui | space between the elements, in pixels (int) |
| `containerColumnWidth` | oui | smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int) |
| `containerRowHeight` | oui | smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int) |
| `containerMaximumRowHeight` | oui | biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int) |

**Méthodes ajoutées par cette classe**

#### `get_elements`

```python
get_elements()
```

```text
get the elements of the container
```

Renvoie : dict ({name: GraphicElement})

#### `get_element`

```python
get_element(name: str)
```

```text
get an element of the container, or of the containers that it contains
```

Renvoie : GraphicElement (None if the name is unknown)

#### `contains`

```python
contains(element: GraphicElement)
```

```text
know if an element is in the container, or in the containers that it contains
```

Renvoie : bool

#### `add_element`

```python
add_element(element: GraphicElement)
```

```text
add an element at the end of the container, it is shown immediately if the container is shown
```

Renvoie : bool (False if the class is locked, if the element has no name or if the name is already used)

#### `remove_element`

```python
remove_element(name: str)
```

```text
remove an element from the container
```

Renvoie : bool (False if the class is locked or if the name is unknown)

#### `replace_elements`

```python
replace_elements(elements: list)
```

```text
replace all the elements together: they are placed only one time, it is faster than add_element for a long list
(an element which is in the old and in the new list stays in the window)
```

Renvoie : bool (False if the class is locked or if an element is not conform: the container does not change)

#### `change_element` *(statique)*

```python
change_element(element: GraphicElement, attributeName: str, value)
```

```text
change an attribute of an element only if it is different: a useless change would draw it again
```

Renvoie : bool (True if the element changed)

#### `set_return_method`

```python
set_return_method(returnMethod)
```

```text
choose the method called when the user presses the key Enter in a field of the container, it receives nothing
(the fields are added before: it is often the method of the main button)
```

Renvoie : bool (False if the value is not a method)

#### `get_text_inputs`

```python
get_text_inputs()
```

```text
get the fields of the container where the user writes a text
```

Renvoie : list (of TextInput)

#### `receive_return`

```python
receive_return(element: GraphicElement, returnMethod)
```

```text
method called when the user presses the key Enter in a field: an other field still empty receives the keyboard, else the method is called
```

Renvoie : None

#### `get_content_area`

```python
get_content_area(width, height)
```

```text
get the area of the elements, written again by the daughters which have a title or a border
```

Renvoie : tuple

#### `get_columns_count`

```python
get_columns_count(width)
```

```text
know how many columns can be used in a width
```

Renvoie : int (from 1 to containerColumns, 0 if the container has no columns)

#### `get_cells`

```python
get_cells(columnsCount: int, columnWidth=0)
```

```text
calculate the column and the row of each visible element: each one takes the first free place
(columnWidth: in pixels, with the space after the column; some elements need more rows when they are narrow, see get_rows_count)
```

Renvoie : dict ({name: (column, row, columns, rows)})

#### `place_cells`

```python
place_cells(columnsCount: int, columnWidth, widerColumns: dict)
```

```text
method used by get_cells for place the visible elements one after the other
(widerColumns: {name of an element: number of columns}, only the ones which do not use their elementColumns)
```

Renvoie : dict ({name: (column, row, columns, rows)})

#### `get_element_rows`

```python
get_element_rows(element: GraphicElement, width)
```

```text
know how many rows an element needs: the spaces between its rows are also used by the element
```

Renvoie : int

#### `place_elements`

```python
place_elements()
```

```text
place all the elements, called when the size or the content changes
```

Renvoie : None

#### `get_content_widget`

```python
get_content_widget()
```

```text
get the widget which contains the elements
```

Renvoie : QtDrawnWidget (None if the container is not shown)

#### `get_content_size`

```python
get_content_size()
```

```text
get the size where the elements are placed
```

Renvoie : tuple (width, height)

#### `set_content_height`

```python
set_content_height(height)
```

```text
method used by place_elements for give the height needed by the elements: only a window can be higher than its screen, see GraphicWindow
```

Renvoie : None

#### `redraw_all`

```python
redraw_all()
```

```text
place and draw again the container and all its elements (example: after a change of theme)
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_widget`, `remove_widget`, `on_resize`, `restore_informations`, `update`, `to_dict`, `from_dict`

## GraphicDisplay

Fichier : [`classes/graphics/elements/displays/graphicDisplay.py`](../../../classes/graphics/elements/displays/graphicDisplay.py) · Hérite de : `GraphicElement`

```text
class mother of the elements which show an information: the user does not change it:

    example of use, any thread can change the value:
        label.displayText = "21 degrees"
```

**Paramètres de création ajoutés par cette classe**

- `displayText: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `displayText` | oui | text shown by the element (str) |

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## GraphicInput

Fichier : [`classes/graphics/elements/inputs/graphicInput.py`](../../../classes/graphics/elements/inputs/graphicInput.py) · Hérite de : `GraphicElement`

```text
class mother of the elements that the user touches or fills:

    example of use:
        slider.set_change_method(lambda value: print("new value:", value))

    the method is called when the user changes the value, never when the program changes it
```

**Paramètres de création ajoutés par cette classe**

- `inputText: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `inputText` | oui | text which explains the element to the user (str) |

**Méthodes ajoutées par cette classe**

#### `set_change_method`

```python
set_change_method(changeMethod)
```

```text
choose the method called when the user changes the value, it receives the new value
(None: nothing is called)
```

Renvoie : bool (False if the value is not a method)

#### `give_change`

```python
give_change(value)
```

```text
method used by the daughters for give the new value to the program: an error of its method never stops the window
```

Renvoie : bool (False if the method of the program raised an error)

#### `get_change_value`

```python
get_change_value()
```

```text
method used by a widget for get the value to send to the program of the application, see WidgetClient
```

Renvoie : str, bool, int or float

#### `receive_change`

```python
receive_change(value)
```

```text
method used by a widget when the user changed the element in another program: the value is checked, kept, then given to the changeMethod
(written again by the daughters which have a value)
```

Renvoie : bool (False if the value is refused)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## GraphicPart

Fichier : [`classes/graphics/elements/parts/graphicPart.py`](../../../classes/graphics/elements/parts/graphicPart.py) · Hérite de : `GraphicElement`

```text
class mother of the parts which compose the graphic elements: text, icon, background, border...:

    a part has no widget: the element which contains it places it, then draws it with draw_part
    (its elementArea is its place in the element)

    example of a mod which changes all the borders:
        from classes.graphics.elements.parts.borderPart import BorderPart as SennaBorderPart

        class BorderPart(SennaBorderPart):
            def draw_part(self, painter):
                ...

        in on_enable: self.register_class(BorderPart, replaceClass=True)
```

**Paramètres de création ajoutés par cette classe**

- `partColor: str = 'text'`
- `partOpacity: int = 100`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `partColor` | oui | color of the part: name of a color of the theme, or #rrggbb (str) |
| `partOpacity` | oui | opacity of the part, from 0 (invisible) to 100 (int) |

**Méthodes ajoutées par cette classe**

#### `draw_part`

```python
draw_part(painter)
```

```text
draw the part in its area, written again by the daughters
```

Renvoie : None

#### `get_theme_color`

```python
get_theme_color(color: str)
```

```text
get a color which can be drawn, from its name in the theme
```

Renvoie : str (#rrggbb)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## GraphicThemeManager

Fichier : [`classes/graphics/graphicThemeManager.py`](../../../classes/graphics/graphicThemeManager.py) · Hérite de : `ElementManager`

```text
class which gives the themes that the user can choose: the ones of senna, of the mods, and its own ones:

    three kinds of themes:
        the ones of senna: GRAPHIC_THEMES in globalValues
        the ones of a mod: register_theme, they disappear with the mod
        the ones of the user: one json file by theme in its folder. A file with the name of a theme of senna takes its place

    example:
        manager = GraphicThemeManager.create_computer_manager("/home/senna/.senna/graphicThemes")
        manager.get_themes_names()                                                              # ["cards", "light", "ocean"...]
        manager.add_theme(GraphicThemeTool.create_theme("my theme", "#102030", "#ff8a3d"))      # writes "my theme.json"
        manager.apply_theme("my theme", "/home/senna/.senna/graphicTheme.json")                 # all the applications take it at their next start
```

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(themesDirectory: str)
```

```text
method used by the interfaces for share the themes kept in a folder of this computer
```

Renvoie : GraphicThemeManager

#### `get_basic_themes`

```python
get_basic_themes()
```

```text
get the themes of senna: a mod can write it again in its daughter
```

Renvoie : dict ({name: GraphicTheme})

#### `get_user_themes`

```python
get_user_themes()
```

```text
get the themes of the folder of the user: a damaged one is ignored
```

Renvoie : dict ({name: GraphicTheme}, {} if they can not be read)

#### `get_themes`

```python
get_themes()
```

```text
get all the themes that the user can choose: the ones of senna, then of the mods, then of the user
```

Renvoie : list(GraphicTheme)

#### `get_themes_names`

```python
get_themes_names()
```

```text
get the names of the themes, in the same order as get_themes
```

Renvoie : list(str)

#### `get_theme`

```python
get_theme(themeName: str)
```

```text
get a theme
```

Renvoie : GraphicTheme (None if it is unknown)

#### `is_user_theme`

```python
is_user_theme(themeName: str)
```

```text
know if a theme is in the folder of the user: only these ones can be removed
```

Renvoie : bool

#### `register_theme`

```python
register_theme(theme: GraphicTheme)
```

```text
method used by a mod for add a theme, kept until the end of the program: nothing is written in the folder of the user
```

Renvoie : bool (False if the class is locked, if the theme is not conform or if its name is already used)

#### `unregister_theme`

```python
unregister_theme(themeName: str)
```

```text
method used by a mod for remove the theme that it added
```

Renvoie : bool (False if the class is locked or if no mod added it)

#### `get_refusal_reason`

```python
get_refusal_reason(theme: GraphicTheme)
```

```text
know why a theme can not be added
```

Renvoie : str ("" if it can be added)

#### `add_theme`

```python
add_theme(theme: GraphicTheme)
```

```text
add a theme in the folder of the user
```

Renvoie : bool (False if the class is locked, if the theme is not conform, if its name is already used or if it can not be saved)

#### `save_theme`

```python
save_theme(theme: GraphicTheme)
```

```text
method used by add_theme for write the file of a theme: only the values which are different from the basic theme
```

Renvoie : bool

#### `remove_theme`

```python
remove_theme(themeName: str)
```

```text
remove a theme of the user: its file is erased
```

Renvoie : bool (False if the class is locked, if it is unknown, or if it is a theme of senna or of a mod)

#### `apply_theme`

```python
apply_theme(themeName: str, filePath: str)
```

```text
write a theme in the file read by the graphic applications, see get_user_theme_path of GraphicApplication
```

Renvoie : bool (False if the class is locked, if the theme is unknown or if the file can not be written)

#### `emit_theme_event`

```python
emit_theme_event(operation: str, theme: GraphicTheme = None, subEvent: str = '')
```

```text
create an event about a theme and emit it: it is written in the log and given to on_event
(theme: None if it is unknown)
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `get_event_classes`, `get_event_text`

## GraphicThemeTool

Fichier : [`classes/tools/graphicThemeTools/graphicThemeTool.py`](../../../classes/tools/graphicThemeTools/graphicThemeTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a graphic theme tool:

    (it calculates colors and creates themes: it keeps nothing and writes nothing, see GraphicThemeManager)

    example:
        GraphicThemeTool.mix_colors("#000000", "#ffffff", 50)                         # "#808080"
        theme = GraphicThemeTool.create_theme("my theme", "#102030", "#ff8a3d")       # all the colors come from these two ones
        GraphicThemeTool.get_unreadable_colors(theme)                                 # [] : all the texts can be read
```

**Méthodes ajoutées par cette classe**

#### `get_color_values` *(statique)*

```python
get_color_values(color: str)
```

```text
get the red, the green and the blue of a color
```

Renvoie : tuple (three int from 0 to 255, None if the color is not conform)

#### `get_color_text` *(statique)*

```python
get_color_text(red, green, blue)
```

```text
get the text of a color from its red, its green and its blue (from 0 to 255, a value too small or too big is corrected)
```

Renvoie : str (#rrggbb, "" if a value is not a number)

#### `mix_colors` *(statique)*

```python
mix_colors(firstColor: str, secondColor: str, percentage=50)
```

```text
mix two colors
(percentage: part of the second color, from 0 to 100)
```

Renvoie : str (#rrggbb, "" if a value is not conform)

#### `change_brightness` *(statique)*

```python
change_brightness(color: str, percentage)
```

```text
get the same color, darker (example: for the night)
(percentage: part of the light kept, from 0 to 100)
```

Renvoie : str (#rrggbb, "" if a value is not conform)

#### `get_luminance` *(statique)*

```python
get_luminance(color: str)
```

```text
get the light of a color, as the eye sees it: green looks lighter than blue
(formula of the WCAG, the rules used for readable web sites)
```

Renvoie : float (from 0 for black to 1 for white, None if the color is not conform)

#### `get_contrast` *(statique)*

```python
get_contrast(firstColor: str, secondColor: str)
```

```text
know if a color can be read on another one (see GRAPHIC_TEXT_CONTRAST)
```

Renvoie : float (from 1 for the same color to 21 for black and white, None if a color is not conform)

#### `is_light_color` *(statique)*

```python
is_light_color(color: str)
```

```text
know if a color is light: a dark text is then easier to read on it than a white one
```

Renvoie : bool (False if the color is not conform)

#### `get_readable_color` *(statique)*

```python
get_readable_color(backgroundColor: str)
```

```text
get the color of a text written on another color: dark on a light color, white on a dark color
```

Renvoie : str

#### `create_colors` *(statique)*

```python
create_colors(backgroundColor: str, accentColor: str)
```

```text
create the colors of a theme from two colors: the cards and the lines are between the background and the text
```

Renvoie : dict ({name: color}, {} if a color is not conform. The colors good, warning and error are not in it: they do not change)

#### `create_theme` *(statique)*

```python
create_theme(name: str, backgroundColor: str, accentColor: str)
```

```text
create a theme from two colors: all the other ones are calculated, the texts stay readable
```

Renvoie : GraphicTheme (None if a value is not conform)

#### `create_night_theme` *(statique)*

```python
create_night_theme(theme: GraphicTheme, brightness=55)
```

```text
create a copy of a theme for the night: black background, and darker colors
(a light theme becomes dark: its names do not change)
```

Renvoie : GraphicTheme (None if a value is not conform)

#### `get_unreadable_colors` *(statique)*

```python
get_unreadable_colors(theme: GraphicTheme)
```

```text
know if the texts of a theme can be read, before its use (see GRAPHIC_READABLE_COLORS)
```

Renvoie : list (names of the colors of the texts, and of the colors behind them: \[("text", "card")\], \[\] if everything can be read, None if it is not a theme)

#### `get_theme_changes` *(statique)*

```python
get_theme_changes(theme: GraphicTheme)
```

```text
get only the values of a theme which are different from the basic theme: the file of the user stays short, and a mod can still change the other ones
```

Renvoie : dict ({} if it is not a conform theme)

#### `build_theme` *(statique)*

```python
build_theme(values: dict)
```

```text
create a theme from the content of a json file: the values which are not in it are the basic ones, the other keys are ignored
```

Renvoie : GraphicTheme (None if a value is not conform)

## KeyboardTool

Fichier : [`classes/tools/keyboardTools/keyboardTool.py`](../../../classes/tools/keyboardTools/keyboardTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a keyboard tool:

    (it knows the keyboards drawn on a touch screen and when they are useful: it draws nothing, see VirtualKeyboard, and it never receives what the user writes)

    example:
        KeyboardTool.get_language_layout("fr")                                       # "azerty"
        KeyboardTool.get_rows("azerty", "letters")                                   # [["1", "2"...], ["a", "z", "e"...], ...]
        KeyboardTool.add_layout("music", {"letters": [["do", "re", "mi"], ["return"]]})    # a mod adds its own keyboard
        KeyboardTool.is_keyboard_needed("auto", isFinger=True)                       # True
```

**Méthodes ajoutées par cette classe**

#### `get_layouts_names` *(statique)*

```python
get_layouts_names()
```

```text
get the names of all the keyboards: those of senna, then the added ones
```

Renvoie : list (of str)

#### `add_layout` *(statique)*

```python
add_layout(name: str, layout: dict)
```

```text
method used by a mod or a program for add a keyboard, until the end of the program
(a keyboard of senna is never replaced; a page which is not written is the one of the basic keyboard)
```

Renvoie : bool (False if a value is not conform, or if the name is the one of a keyboard of senna)

#### `remove_layout` *(statique)*

```python
remove_layout(name: str)
```

```text
remove a keyboard added by add_layout
```

Renvoie : bool (False if it does not exist)

#### `get_language_layout` *(statique)*

```python
get_language_layout(language: str = 'fr')
```

```text
get the keyboard of a language
```

Renvoie : str (name of the keyboard)

#### `get_rows` *(statique)*

```python
get_rows(name: str, page: str = 'letters')
```

```text
get the keys of a page of a keyboard
```

Renvoie : list of rows, each one is a list of str (\[\] if the keyboard or the page does not exist)

#### `get_key_text` *(statique)*

```python
get_key_text(key: str, isUpper: bool = False)
```

```text
get what a key writes in the field
```

Renvoie : str ("" for a key which writes nothing, example: shift)

#### `get_accents` *(statique)*

```python
get_accents(key: str, isUpper: bool = False)
```

```text
get the characters shown when the finger stays on a key
```

Renvoie : list (of str)

#### `is_keyboard_needed` *(statique)*

```python
is_keyboard_needed(mode: str = 'auto', isFinger: bool = False)
```

```text
know if the keyboard must be drawn on the screen: on a computer with a real keyboard, it would hide the window for nothing
    - auto: the user touched the field with the finger, or the computer has no real keyboard (example: a Raspberry Pi with only a touch screen)
    - always, never: nothing is checked
```

Renvoie : bool

## PictureTool

Fichier : [`classes/tools/qtTools/pictureTool.py`](../../../classes/tools/qtTools/pictureTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a picture tool:

    (it searches and reads the photos and the wallpapers: for draw them, see draw_picture of the QtTool)

    a large photo takes time: read_picture can be used in a thread, then create_screen_picture must be called by the thread of the window

    example:
        names = PictureTool.find_pictures("/home/senna/photos")                          # ["cat.jpg", "holidays.png"]
        image = PictureTool.read_picture("/home/senna/photos/cat.jpg", 1280, 800)        # its borders are cut, it fills the screen
        picture = PictureTool.create_screen_picture(image)
```

**Méthodes ajoutées par cette classe**

#### `find_pictures` *(statique)*

```python
find_pictures(folderPath: str, maximum: int = 300)
```

```text
get the names of the pictures of a folder, in alphabetical order (the folders in it are not read)
```

Renvoie : list(str) (\[\] if the folder can not be read)

#### `get_picture_path` *(statique)*

```python
get_picture_path(folderPath: str, name: str)
```

```text
get the path of a picture chosen by a user: it can not leave the folder
```

Renvoie : str ("" if the name is not conform)

#### `read_picture` *(statique)*

```python
read_picture(filePath: str, width: int, height: int)
```

```text
read a picture which fills an area: it keeps its proportions, its borders are cut if needed
(it can be used in a thread. A large photo is directly read in its small size: much faster)
```

Renvoie : QImage (None if it is not a picture, or if Qt is not installed)

#### `create_screen_picture` *(statique)*

```python
create_screen_picture(image, pixelRatio=1)
```

```text
prepare a picture read by read_picture for draw it quickly, in the thread of the window
(pixelRatio: number of real pixels for a pixel of the window, see get_pixel_ratio of the QtTool)
```

Renvoie : QPixmap (None if it is not a picture, or if it is not the thread of the window)

#### `get_average_color` *(statique)*

```python
get_average_color(image)
```

```text
get the average color of a picture, for example for know if a text written on it must be dark or white
```

Renvoie : str (#rrggbb, "" if it is not a picture)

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

#### `get_widget_area` *(statique)*

```python
get_widget_area(widget)
```

```text
get the place of a widget in the one which contains it
```

Renvoie : tuple ((left, top, width, height), (0, 0, 0, 0) if the widget is not conform)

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

#### `start_animation` *(statique)*

```python
start_animation(method, startValue, endValue, duration, endMethod=None)
```

```text
move something softly: the method receives the values one after the other, from startValue to endValue, slower at the end
(duration: in seconds, endMethod: called at the end, without value)
```

Renvoie : QVariantAnimation (None if it can not be started, keep it: the animation stops when nobody uses it)

#### `stop_animation` *(statique)*

```python
stop_animation(animation)
```

```text
stop an animation created by start_animation: its endMethod is not called
```

Renvoie : bool (False if the value is not an animation)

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
create_widget(parent=None, drawMethod=None, closeMethod=None, resizeMethod=None)
```

```text
create an empty widget
    - parent: widget which contains the new one (None: the widget is a window)
    - drawMethod: method called each time the widget must be drawn, it receives (painter, width, height)
    - closeMethod: method called when the user closes the window
    - resizeMethod: method called when the size changes, it receives (width, height)
```

Renvoie : QtDrawnWidget (None if the widget can not be created)

#### `create_window` *(statique)*

```python
create_window(title: str, width: int = 1280, height: int = 800, drawMethod=None, closeMethod=None, resizeMethod=None)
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
show a widget or a window, on all the screen with isFullScreen=True (example: a tablet on a wall), or in its frame again with isFullScreen=False
```

Renvoie : bool

#### `is_widget_visible` *(statique)*

```python
is_widget_visible(widget)
```

```text
know if a widget is shown: False if one of the widgets which contain it is hidden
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

#### `delete_widget` *(statique)*

```python
delete_widget(widget)
```

```text
remove definitively a widget, Qt deletes it a little later
```

Renvoie : bool

#### `enable_widget` *(statique)*

```python
enable_widget(widget, isEnabled: bool = True)
```

```text
allow or refuse to the user to use a widget (example: a text field)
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

#### `grab_widget` *(statique)*

```python
grab_widget(widget)
```

```text
get the picture of a widget, also in a window shown in a browser: its listener lets Qt draw during this time, see listen_drawing
```

Renvoie : QPixmap (None if the value is not a widget)

#### `save_widget_picture` *(statique)*

```python
save_widget_picture(widget, filePath: str)
```

```text
save a picture of a widget in a file (.png, .jpg), its folder must exist
```

Renvoie : bool

#### `raise_widget` *(statique)*

```python
raise_widget(widget)
```

```text
put a widget above the other ones of its window
```

Renvoie : bool

#### `show_window_in_front` *(statique)*

```python
show_window_in_front(window)
```

```text
show a window above those of the other programs, even if it is hidden or reduced in the bar of the system
```

Renvoie : bool

#### `allow_other_windows` *(statique)*

```python
allow_other_windows()
```

```text
method used by the program touched by the user, just before asking to another one to call show_window_in_front
(windows refuses it without this authorization, the other systems do not need it)
```

Renvoie : bool (False if windows refuses: this program is not the one used by the user)

#### `create_window_picture` *(statique)*

```python
create_window_picture(window, width: int, height: int, quality: int = 88)
```

```text
create a small picture of what a window shows, in the format jpg, example: for show it in another program
(width, height: maximum size, the picture keeps the shape of the window)
```

Renvoie : bytes (b"" if a value is not conform)

#### `give_focus` *(statique)*

```python
give_focus(widget)
```

```text
give the keyboard to a widget, for example to a text field: the user writes without touching it
```

Renvoie : bool

#### `create_blurred_picture` *(statique)*

```python
create_blurred_picture(widget, strength: int = 5)
```

```text
create a blurred picture of what a widget shows: nobody can read its texts anymore
(strength: number of times that the picture is divided by two, then enlarged; the details are really lost, they are not only hidden)
```

Renvoie : QPixmap (None if the picture can not be created)

#### `create_text_field` *(statique)*

```python
create_text_field(parent, text: str = '', placeholder: str = '', isHidden: bool = False, maxLength: int = 1000, changeMethod=None)
```

```text
create a field where the user writes a text on one line
    - placeholder: text shown when the field is empty
    - isHidden: the characters are replaced by points (example: a password)
    - changeMethod: method called at each change made by the user, it receives the text
```

Renvoie : QLineEdit (None if the field can not be created)

#### `set_return_method` *(statique)*

```python
set_return_method(field, returnMethod)
```

```text
choose the method called when the user presses the key Enter in a field, it receives nothing
```

Renvoie : bool

#### `set_text_field_number` *(statique)*

```python
set_text_field_number(field, isNumber: bool = True)
```

```text
say that a field only receives a number: a keyboard drawn on the screen shows the digits
```

Renvoie : bool

#### `is_text_field_number` *(statique)*

```python
is_text_field_number(field)
```

```text
know if a field only receives a number
```

Renvoie : bool

#### `set_text_field_own_keys` *(statique)*

```python
set_text_field_own_keys(field, hasOwnKeys: bool = True)
```

```text
say that a field has its own keys next to it, example: a PIN pad: the keyboard of the screen does not come
```

Renvoie : bool

#### `has_text_field_own_keys` *(statique)*

```python
has_text_field_own_keys(field)
```

```text
know if a field has its own keys next to it
```

Renvoie : bool

#### `add_text_in_field` *(statique)*

```python
add_text_in_field(field, text: str)
```

```text
write a text at the place of the cursor like a real keyboard does: the selected text is replaced, and the changeMethod is called
```

Renvoie : bool (False if the field is disabled or if a value is not conform)

#### `erase_in_field` *(statique)*

```python
erase_in_field(field)
```

```text
erase the character before the cursor, or the selected text, like a real keyboard does
```

Renvoie : bool (False if the field is disabled or if the value is not a field)

#### `press_return_in_field` *(statique)*

```python
press_return_in_field(field)
```

```text
do the same work as the key Enter in a field, see set_return_method
```

Renvoie : bool (False if the field is disabled or if the value is not a field)

#### `listen_text_fields` *(statique)*

```python
listen_text_fields(fieldMethod, keyMethod=None)
```

```text
know where the user writes in the program, example: for show a keyboard on the screen
    - fieldMethod: receives the field and True if the finger touched it, each time the user comes in a field or touches it again; (None, False) when there is no field anymore
    - keyMethod: receives nothing, called when the user writes with a real keyboard (the key is never given)
```

Renvoie : QtTextFieldListener (None if a value is not a method)

#### `stop_listen_text_fields` *(statique)*

```python
stop_listen_text_fields(listener)
```

```text
stop a listener created by listen_text_fields
```

Renvoie : bool

#### `listen_arrows` *(statique)*

```python
listen_arrows(window, arrowMethod)
```

```text
receive the arrows of a real keyboard pressed in a window, never the ones pressed in a text field
(arrowMethod: receives ARROW_LEFT, ARROW_RIGHT, ARROW_UP or ARROW_DOWN)
```

Renvoie : QtArrowListener (None if the value is not a method, or if the window was never shown)

#### `give_arrow` *(statique)*

```python
give_arrow(window, arrow: str)
```

```text
give to a window an arrow pressed on another keyboard, example: the one of a browser
```

Renvoie : bool (False if a value is not conform)

#### `show_field_above` *(statique)*

```python
show_field_above(window, field, height, margin=0)
```

```text
move the content of a window so that a field is above a height (example: the top of a keyboard drawn on the screen)
(a scroll area becomes smaller and goes to the field, another widget goes up: the program places them again when the keyboard leaves)
```

Renvoie : bool (False if a value is not conform, or if the field is not in the window)

#### `is_text_field` *(statique)*

```python
is_text_field(widget)
```

```text
know if a value is a field created by create_text_field, still in the window
```

Renvoie : bool

#### `set_text_field_style` *(statique)*

```python
set_text_field_style(field, textColor: str, selectionColor: str, size=14, families: list = None)
```

```text
choose the appearance of a text field: its background is transparent, the widget which contains it draws it
```

Renvoie : bool

#### `set_text_field_text` *(statique)*

```python
set_text_field_text(field, text: str)
```

```text
change the text of a field, the changeMethod is not called
```

Renvoie : bool

#### `listen_touch` *(statique)*

```python
listen_touch(widget, gestureMethod)
```

```text
receive the gestures of the finger, or of the mouse, on a widget (see the touch values of globalValues)
(gestureMethod receives the name of the gesture and its point: ("tap", (x, y)), its order is: press, drag..., gesture, release)
```

Renvoie : bool

#### `listen_drop` *(statique)*

```python
listen_drop(widget, dropMethod)
```

```text
receive the files and the folders that the user drops on a widget, from the file explorer of the computer
(dropMethod: receives the list of their paths, nothing is copied or moved by Qt)
```

Renvoie : bool

#### `choose_folder` *(statique)*

```python
choose_folder(title: str = '', parentWidget=None)
```

```text
ask to the user to choose a folder of the computer, in the window of its system: the method waits its answer
```

Renvoie : str ("" if the user chose nothing, or if there is no window)

#### `listen_activity` *(statique)*

```python
listen_activity(activityMethod)
```

```text
know that somebody uses the program: each touch, movement of the mouse or key calls a method
(example: a screen which locks itself when nobody uses it; the method receives nothing and must be very short)
```

Renvoie : QtActivityListener (to give to stop\_listen\_activity, None if it can not be created)

#### `stop_listen_activity` *(statique)*

```python
stop_listen_activity(listener)
```

```text
stop a listener given by listen_activity
```

Renvoie : bool (False if it is not a listener)

#### `stop_listen_touch` *(statique)*

```python
stop_listen_touch(widget)
```

```text
stop receiving the gestures of a widget
```

Renvoie : bool (False if the widget was not listened)

#### `create_scroll_area` *(statique)*

```python
create_scroll_area(parentWidget)
```

```text
create an area whose content can be higher than itself: the finger or the wheel of the mouse scrolls it
(the elements are put in get_scroll_content)
```

Renvoie : QScrollArea (None if the area can not be created)

#### `get_scroll_content` *(statique)*

```python
get_scroll_content(area)
```

```text
get the widget which moves in a scroll area
```

Renvoie : QtDrawnWidget (None if the value is not a scroll area)

#### `set_scroll_height` *(statique)*

```python
set_scroll_height(area, height)
```

```text
choose the height of the content of a scroll area, never lower than the area
```

Renvoie : bool

#### `scroll_to_top` *(statique)*

```python
scroll_to_top(area)
```

```text
show the beginning of a scroll area
```

Renvoie : bool

#### `enable_touch_scroll` *(statique)*

```python
enable_touch_scroll(widget)
```

```text
scroll the content of a scroll area with the finger, like on a phone
```

Renvoie : bool

#### `stop_touch_scroll` *(statique)*

```python
stop_touch_scroll(widget)
```

```text
stop the movement of the scroll areas which contain a widget: the finger on the screen does not scroll them anymore
(they can be scrolled again at the next touch)
```

Renvoie : bool

#### `keep_touch` *(statique)*

```python
keep_touch(widget)
```

```text
keep the finger on a listened widget: a movement which begins on it never scrolls the window
(example: a wheel of colors, where the finger goes in all the directions)
```

Renvoie : bool

#### `listen_drawing` *(statique)*

```python
listen_drawing(window)
```

```text
follow the changes of a window without screen: draw_window_changes gives them
(Qt does not draw the window itself anymore: do not use it for a window shown on a real screen)
```

Renvoie : QtDrawingListener (None if the value is not a window)

#### `stop_listen_drawing` *(statique)*

```python
stop_listen_drawing(listener)
```

```text
stop following the changes of a window
```

Renvoie : bool

#### `draw_window_changes` *(statique)*

```python
draw_window_changes(listener, squareSize: int = 64)
```

```text
draw in the picture of the listener the places of the window which changed since the last call
(the picture is compared by squares: a place drawn again with the same colors is not given)
```

Renvoie : list of tuple (left, top, width, height), in points of the picture (all the picture the first time, or if the size of the window changed)

#### `get_picture_size` *(statique)*

```python
get_picture_size(picture)
```

```text
get the size of a picture, in points of the screen
```

Renvoie : tuple ((width, height), (0, 0) if the value is not a picture)

#### `get_changed_areas` *(statique)*

```python
get_changed_areas(picture, lastPicture, squareSize: int = 64)
```

```text
compare two pictures of the same size, by squares
```

Renvoie : list of tuple (left, top, width, height) (\[\] if the pictures are the same, or if they can not be compared)

#### `compress_picture` *(statique)*

```python
compress_picture(picture, area: tuple, quality: int = 88)
```

```text
transform a part of a picture in the format jpg
(quality: from 0 to 100)
```

Renvoie : bytes (b"" if a value is not conform)

#### `resize_widget` *(statique)*

```python
resize_widget(widget, width, height)
```

```text
change the size of a window
```

Renvoie : bool

#### `give_touch` *(statique)*

```python
give_touch(window, gesture: str, point: tuple)
```

```text
give to a window the touch of a finger which is on another screen
(gesture: TOUCH_PRESS, TOUCH_DRAG, TOUCH_RELEASE, or TOUCH_CANCEL if the finger is used for something else; point: (x, y) in the window)
```

Renvoie : bool (False if a value is not conform)

#### `give_wheel` *(statique)*

```python
give_wheel(window, movement, point: tuple)
```

```text
give to a window the wheel of a mouse which is on another screen: what is under the mouse is scrolled
(movement: in pixels, positive for go down; point: (x, y) of the mouse in the window)
```

Renvoie : bool (False if a value is not conform, or if nothing can be scrolled there)

#### `get_kept_areas` *(statique)*

```python
get_kept_areas(window)
```

```text
get the places of a window which keep the finger, see keep_touch: a browser must not scroll its page from them
```

Renvoie : list (\[left, top, width, height\] of each one, in the window)

#### `get_text_fields` *(statique)*

```python
get_text_fields(window)
```

```text
get the fields of a window where the user can write
```

Renvoie : list of QLineEdit

#### `is_field_reachable` *(statique)*

```python
is_field_reachable(window, field)
```

```text
know if the user sees a field: it is not scrolled out of the window, and nothing is above it
```

Renvoie : bool

#### `describe_text_field` *(statique)*

```python
describe_text_field(window, field)
```

```text
get the place and the text of a field, a hidden text (example: a password) is never given
```

Renvoie : dict ({} if a value is not conform)

#### `write_text_field` *(statique)*

```python
write_text_field(field, text: str)
```

```text
write in a field like the user does: the changeMethod is called
```

Renvoie : bool

#### `draw_rectangle` *(statique)*

```python
draw_rectangle(painter, area: tuple, color: str, secondColor: str = '', radius=0, opacity=100, borderColor: str = '', borderWidth=1, isHorizontal: bool = False)
```

```text
draw a full rectangle
    - secondColor: the color changes softly from color (top) to secondColor (bottom)
    - radius: size of the rounded corners
    - isHorizontal: the color changes from the left to the right
```

Renvoie : bool

#### `draw_border` *(statique)*

```python
draw_border(painter, area: tuple, color: str, width=1, radius=0, opacity=100)
```

```text
draw only the border of a rectangle, its center stays empty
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

#### `draw_polygon` *(statique)*

```python
draw_polygon(painter, points: list, color: str, opacity=100)
```

```text
fill the area between several points: [(x, y), (x, y)...]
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

#### `draw_color_wheel` *(statique)*

```python
draw_color_wheel(painter, center: tuple, radius)
```

```text
draw a circle with all the colors: red on the right, then yellow, green, cyan, blue and pink in the direction opposite to a clock
(pure colors on the border, white in the center; it is heavy: draw it in a picture, see create_picture)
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

#### `get_pixel_ratio` *(statique)*

```python
get_pixel_ratio(painter)
```

```text
get the precision of the screen where a painter draws: 2 for a very precise screen, see create_picture
```

Renvoie : float (1.0 if the painter can not draw)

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

#### `read_picture` *(statique)*

```python
read_picture(data: bytes)
```

```text
read a picture received from another program (.png, .jpg...)
```

Renvoie : QPixmap (None if the data is not a picture)

#### `load_vector_picture` *(statique)*

```python
load_vector_picture(filePath: str, color: str)
```

```text
read a vector picture (.svg) in a file: it stays precise with all the sizes
(color: it replaces "currentColor" in the file, the color of the lines of the icons)
```

Renvoie : QSvgRenderer (None if the file is not a vector picture, or if this part of Qt is not installed)

#### `draw_vector_picture` *(statique)*

```python
draw_vector_picture(painter, area: tuple, picture, opacity=100)
```

```text
draw a picture given by load_vector_picture, stretched to the size of the area
```

Renvoie : bool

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

    gestures (see the touch values of globalValues):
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

## ArcPart

Fichier : [`classes/graphics/elements/parts/arcPart.py`](../../../classes/graphics/elements/parts/arcPart.py) · Hérite de : `GraphicPart`

```text
part which draws the line of a round gauge:

    example: two parts for a gauge, a dark complete line, and the line of the value on it
```

**Paramètres de création ajoutés par cette classe**

- `partPercentage: int = 100`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `partPercentage` | oui | part of the line which is drawn, from the left (int) |

**Méthodes de ses mères réécrites par cette classe** : `draw_part`, `update`, `to_dict`, `from_dict`

## BackgroundPart

Fichier : [`classes/graphics/elements/parts/backgroundPart.py`](../../../classes/graphics/elements/parts/backgroundPart.py) · Hérite de : `GraphicPart`

```text
part which draws the background of an element:

    the color changes softly from partColor (top) to partSecondColor (bottom)
```

**Paramètres de création ajoutés par cette classe**

- `partSecondColor: str = ''`
- `partRadius: int = -1`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `partSecondColor` | oui | color of the bottom of the part (empty: only partColor is used) (str) |
| `partRadius` | oui | size of the rounded corners in pixels, GRAPHIC\_THEME\_RADIUS for use the size of the theme (int) |

**Méthodes ajoutées par cette classe**

#### `get_radius`

```python
get_radius()
```

```text
get the size of the rounded corners: never more than the half of the part
```

Renvoie : int or float

**Méthodes de ses mères réécrites par cette classe** : `draw_part`, `update`, `to_dict`, `from_dict`

## Banner

Fichier : [`classes/graphics/elements/displays/banners/banner.py`](../../../classes/graphics/elements/displays/banners/banner.py) · Hérite de : `GraphicDisplay`

```text
banner: an icon, a title, and a text under it:

    example of use:
        Banner(bannerIcon="☀", bannerTitle="Good morning", displayText="21 degrees outside", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `bannerTitle: str = ''`
- `bannerIcon: str = ''`
- `bannerColor: str = 'accent'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `bannerTitle` | oui | title of the banner (str) |
| `bannerIcon` | oui | character shown as an icon (str) |
| `bannerColor` | oui | color of the icon and of the line on the left (str) |

**Méthodes ajoutées par cette classe**

#### `get_banner_color`

```python
get_banner_color()
```

```text
get the color of the icon and of the line
```

Renvoie : str

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `update`, `to_dict`, `from_dict`

## Button

Fichier : [`classes/graphics/elements/inputs/buttons/button.py`](../../../classes/graphics/elements/inputs/buttons/button.py) · Hérite de : `GraphicInput`

```text
button with a text:

    the changeMethod receives the name of the button: one method can be used by several buttons

    example of use:
        button = Button(elementName="open", inputText="Open", buttonIsMain=True, readOnly=False)
        button.set_change_method(lambda name: print(name))
```

**Paramètres de création ajoutés par cette classe**

- `buttonIsMain: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `buttonIsMain` | oui | allow to know if it is the most important button: it has the luminous color of the theme (bool) |

**Méthodes ajoutées par cette classe**

#### `get_background_color`

```python
get_background_color()
```

```text
get the color of the button now
```

Renvoie : str

#### `get_text_color`

```python
get_text_color()
```

```text
get a color which can be read on the button
```

Renvoie : str

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `on_press`, `on_release`, `on_tap`, `update`, `to_dict`, `from_dict`

## CalendarInput

Fichier : [`classes/graphics/elements/inputs/calendarInput.py`](../../../classes/graphics/elements/inputs/calendarInput.py) · Hérite de : `GraphicInput`

```text
calendar of one month: the user chooses a day with the finger, the arrows change the month:

    the changeMethod receives the chosen day, written like 2019-03-08
    a marked day has a point under its number: the program says which days have something, the calendar keeps nothing
    today has the main color of the theme

    example of use:
        calendar = CalendarInput(elementName="calendar", calendarMarkedDates=["2027-01-05"], readOnly=False)
        calendar.set_change_method(self.show_day)
```

**Paramètres de création ajoutés par cette classe**

- `calendarMonth: str = ''`
- `calendarChosenDate: str = ''`
- `calendarMarkedDates: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `calendarMonth` | oui | month shown, written like 2019-03, "" for the one of today (str) |
| `calendarChosenDate` | oui | day chosen by the user, written like 2019-03-08, "" if nothing is chosen (str) |
| `calendarMarkedDates` | oui | days which have a point (list(str)) |

**Méthodes ajoutées par cette classe**

#### `get_shown_month`

```python
get_shown_month()
```

```text
get the month shown: the chosen one, or the one of today
```

Renvoie : tuple (year, month)

#### `get_today`

```python
get_today()
```

```text
get the day of today, in the local time of the computer
```

Renvoie : str (written like 2019-03-08)

#### `get_shown_dates`

```python
get_shown_dates()
```

```text
get the days in the order of the drawing: seven by line, the monday first
```

Renvoie : list(str) ("" for a place without day)

#### `show_next_month`

```python
show_next_month(count: int = 1)
```

```text
show another month (count: 1 for the next one, -1 for the previous one)
```

Renvoie : bool (False if the class is locked or if python does not know this month)

#### `place_day`

```python
place_day(index: int, date: str, left, top, width, height)
```

```text
place one day: its circle if it is today or if it is chosen, its number, and its point if it is marked
```

Renvoie : None

#### `get_date_at`

```python
get_date_at(point: tuple)
```

```text
get the day which is under the finger
```

Renvoie : str ("" if there is no day)

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `get_change_value`, `receive_change`, `on_tap`, `update`, `to_dict`, `from_dict`

## Card

Fichier : [`classes/graphics/elements/containers/card.py`](../../../classes/graphics/elements/containers/card.py) · Hérite de : `GraphicContainer`

```text
rounded card with a title, which contains other elements:

    example of use:
        card = Card(elementName="light", cardTitle="Light", containerColumns=1, readOnly=False)
        card.add_element(RoundGauge(elementName="intensity", gaugeValue=80, readOnly=False))

    the theme chooses the shadow, the light and the border, see GraphicTheme
```

**Paramètres de création ajoutés par cette classe**

- `cardTitle: str = ''`
- `cardLightColor: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `cardTitle` | oui | title of the card (str) |
| `cardLightColor` | oui | color of the light in the card (empty: no light) (str) |

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `get_content_area`, `update`, `to_dict`, `from_dict`

## ChoiceInput

Fichier : [`classes/graphics/elements/inputs/choiceInput.py`](../../../classes/graphics/elements/inputs/choiceInput.py) · Hérite de : `GraphicInput`

```text
list where the user chooses one value with the finger:

    each choice is a small button, the chosen one has the main color
    the changeMethod receives the value of the choice, not its name
    the element takes the number of rows that its choices need in a container with columns

    example of use:
        choices = [{"value": 0, "name": "Off"}, {"value": 1, "name": "Blinking"}]
        choiceInput = ChoiceInput(elementName="mode", inputChoices=choices, choiceValue=0, readOnly=False)
        choiceInput.set_change_method(lambda value: print(value))
```

**Paramètres de création ajoutés par cette classe**

- `choiceValue=None`
- `inputChoices: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `choiceValue` | oui | value of the chosen choice, a value which is not in the choices shows no choice (bool, int, float or str (None: nothing is chosen)) |
| `inputChoices` | oui | choices proposed to the user, example: \[{"value": 0, "name": "Off"}, {"value": 1, "name": "Blinking"}\] (list(dict)) |

**Méthodes ajoutées par cette classe**

#### `compare_values` *(statique)*

```python
compare_values(firstValue, secondValue)
```

```text
know if two values are the same
(for python True == 1: here they are different)
```

Renvoie : bool

#### `have_choice`

```python
have_choice(value)
```

```text
know if a value is one of the choices
```

Renvoie : bool

#### `is_chosen`

```python
is_chosen(value)
```

```text
know if a choice has the main color
```

Renvoie : bool

#### `choose_value`

```python
choose_value(value)
```

```text
choose a value, and give it to the program
(the value already chosen is given too: a slow device can have lost the first order)
```

Renvoie : bool (False if it is not one of the choices)

#### `get_columns_count`

```python
get_columns_count(width)
```

```text
know how many choices are on a row: as many as possible, never more than the number of choices
```

Renvoie : int

#### `get_needed_height`

```python
get_needed_height(width)
```

```text
know the height needed by all the choices
```

Renvoie : float (in pixels)

#### `get_places`

```python
get_places(width, height)
```

```text
calculate the place of each choice
(not enough height: the choices become less high, until all of them are visible)
```

Renvoie : list of \[left, top, width, height\]

**Méthodes de ses mères réécrites par cette classe** : `get_rows_count`, `create_parts`, `place_parts`, `get_change_value`, `receive_change`, `on_tap`, `update`, `to_dict`, `from_dict`

## CirclePart

Fichier : [`classes/graphics/elements/parts/circlePart.py`](../../../classes/graphics/elements/parts/circlePart.py) · Hérite de : `GraphicPart`

```text
part which draws a full circle in the center of its area:

    example: handle of a slider, light of a state
```

**Méthodes de ses mères réécrites par cette classe** : `draw_part`

## ColorPicker

Fichier : [`classes/graphics/elements/inputs/colorPicker.py`](../../../classes/graphics/elements/inputs/colorPicker.py) · Hérite de : `GraphicInput`

```text
palette where the user chooses a color with the finger or the mouse:

    a wheel with all the colors, a line for the brightness, and some ready colors
    the changeMethod receives the new color ("#ff8800"), during the movement of the finger

    example of use:
        picker = ColorPicker(elementName="lamp", pickerColor="#ff8800", elementRows=3, readOnly=False)
        picker.set_change_method(lambda color: print(color))

    a slow device (example: a light bulb) must only receive the last color, when the finger leaves the screen:
        picker.set_gesture_method(TOUCH_RELEASE, lambda picker: bulb.set_color(picker.pickerColor))
```

**Paramètres de création ajoutés par cette classe**

- `pickerColor: str = '#ffffff'`
- `pickerHasBrightness: bool = True`
- `pickerColors: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `pickerColor` | oui | color chosen: #rrggbb (str) |
| `pickerHasBrightness` | oui | allow to know if the line of the brightness is shown, without it the user only chooses bright colors (bool) |
| `pickerColors` | oui | ready colors, chosen with only one touch, \[\] for show nothing (list of #rrggbb) |

**Méthodes ajoutées par cette classe**

#### `get_shade_from_color` *(statique)*

```python
get_shade_from_color(color: str)
```

```text
get the place of a color in the palette
    - hue: place around the wheel (0: red, 1/3: green, 2/3: blue)
    - saturation: distance from the center of the wheel (0: white, 1: pure color)
    - brightness: place on the line (0: black)
```

Renvoie : tuple ((hue, saturation, brightness), each one from 0 to 1)

#### `get_color_from_shade` *(statique)*

```python
get_color_from_shade(shade: tuple)
```

```text
get the color of a place of the palette
```

Renvoie : str (#rrggbb)

#### `is_light_color` *(statique)*

```python
is_light_color(color: str)
```

```text
know if a color is light for the eyes: green looks lighter than red, and red lighter than blue
```

Renvoie : bool

#### `get_shade`

```python
get_shade()
```

```text
get the place of the chosen color in the palette
(the last place of the finger is kept: all the places of the wheel give the same black, and the circle would jump)
```

Renvoie : tuple ((hue, saturation, brightness), each one from 0 to 1)

#### `choose_shade`

```python
choose_shade(shade: tuple)
```

```text
choose a color from its place in the palette, and give it to the program if it changed
```

Renvoie : None

#### `choose_color`

```python
choose_color(color: str)
```

```text
choose a color, and give it to the program if it changed
```

Renvoie : None

#### `get_places`

```python
get_places(width, height)
```

```text
calculate the places of the wheel, of the line and of the ready colors
(high element: they are under the wheel, wide element: they are on its right)
```

Renvoie : dict ({"wheel": \[left, top, width, height\], "line": \[...\], "color0": \[...\]...}, without the line if it is not shown)

#### `get_choices_size`

```python
get_choices_size(width, size, space)
```

```text
method used by get_places for know the place taken by the line and the ready colors
(size: size of a color, space: space between two of them)
```

Renvoie : tuple ((number of ready colors on a row, height of all the rows))

#### `place_handle`

```python
place_handle(name: str, center: tuple, size, color: str, limits: list)
```

```text
place the two circles which show the choice: a border, and the color in it
(limits: area of the element, a circle is never cut by its border)
```

Renvoie : None

#### `is_touched`

```python
is_touched()
```

```text
know if the finger is on the palette
(example: the color given by a light bulb must wait, the circle must not leave the finger)
```

Renvoie : bool

#### `find_touched_part`

```python
find_touched_part(point: tuple)
```

```text
know which part of the palette is under the finger
```

Renvoie : str ("wheel", "line", name of a ready color, or "" if there is nothing)

#### `touch_wheel`

```python
touch_wheel(point: tuple)
```

```text
choose the color of the wheel under the finger
(a finger out of the wheel chooses the nearest color, on its border)
```

Renvoie : None

#### `touch_line`

```python
touch_line(point: tuple)
```

```text
choose the brightness under the finger
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `get_change_value`, `receive_change`, `on_press`, `on_drag`, `on_release`, `update`, `to_dict`, `from_dict`

## ColorWheelPart

Fichier : [`classes/graphics/elements/parts/colorWheelPart.py`](../../../classes/graphics/elements/parts/colorWheelPart.py) · Hérite de : `GraphicPart`

```text
part which draws a circle with all the colors in the center of its area: pure colors on the border, white in the center

    example: wheel of a ColorPicker
    (partColor is not used)
```

**Méthodes ajoutées par cette classe**

#### `draw_wheel`

```python
draw_wheel(painter, width, height)
```

```text
method used by draw_part for draw the wheel in its picture
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `draw_part`

## Curve

Fichier : [`classes/graphics/elements/inputs/curve.py`](../../../classes/graphics/elements/inputs/curve.py) · Hérite de : `GraphicInput`

```text
curve of a measure: the time from left to right, the values from bottom to top

    the finger on the curve shows the value of a moment, the changeMethod receives its time (number of seconds since 1970, in UTC)
    a period without measure is a hole in the curve: the curve never invents a value
    the pale area behind the line goes from the smallest to the biggest measure of each point
    inputText is shown in the middle when there is no point
    the hours and the dates are in the local time of the computer

    example of use:
        curve = Curve(elementName="temperature", elementColumns=3, readOnly=False)
        curve.show_history(manager.get_history(sensor.uuid, MEASURE_SENSOR_TEMPERATURE))
```

**Paramètres de création ajoutés par cette classe**

- `curvePoints: list = None`
- `curveStart: float = 0`
- `curveEnd: float = 0`
- `curvePointDuration: int = 300`
- `curveUnit: str = ''`
- `curveColor: str = 'accent'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `curvePoints` | oui | points of the curve, the oldest first, see MeasureHistory (list) |
| `curveStart` | oui | beginning of the period, number of seconds since 1970 in UTC (0: the first point) (float) |
| `curveEnd` | oui | end of the period, number of seconds since 1970 in UTC (0: the last point) (float) |
| `curvePointDuration` | oui | duration of each point, in seconds: a longer time between two points is a hole (int) |
| `curveUnit` | oui | unit written after the values: "°C", "%"... (str) |
| `curveColor` | oui | color of the line: name of a color of the theme, or #rrggbb (str) |

**Méthodes ajoutées par cette classe**

#### `get_value_step` *(statique)*

```python
get_value_step(minimum, maximum)
```

```text
choose the distance between two horizontal lines: 1, 2 or 5, or these numbers multiplied or divided by 10, 100...
```

Renvoie : float

#### `get_value_marks` *(statique)*

```python
get_value_marks(minimum, maximum)
```

```text
get the values written on the left of the curve: the first one is under the minimum, the last one over the maximum
```

Renvoie : list of (value, text) (from 2 to CURVE\_MAX\_LINES values)

#### `get_date_marks` *(statique)*

```python
get_date_marks(startTime, endTime)
```

```text
get the hours or the dates written under the curve, in the local time: round hours, days or months
```

Renvoie : list of (time, text) (\[\] if the period is not a real one)

#### `get_days_dates` *(statique)*

```python
get_days_dates(startDate: datetime, endDate: datetime, steps: list)
```

```text
method used by get_date_marks for get the round hours or the days of a period, counted from the midnight of the first day
(steps: durations proposed between two dates, the first one with which there are not too many dates is used)
```

Renvoie : list(datetime)

#### `get_months_dates` *(statique)*

```python
get_months_dates(startDate: datetime, endDate: datetime)
```

```text
method used by get_date_marks for get the first days of the months of a long period
```

Renvoie : list(datetime)

#### `get_number_text` *(statique)*

```python
get_number_text(value)
```

```text
write a measure for the user: 2 decimals maximum, without useless zero
```

Renvoie : str

#### `show_history`

```python
show_history(history: MeasureHistory, startTime=0, endTime=0)
```

```text
show a history in place of the old one, the moment chosen by the user stays chosen if it is still in the period
```

Renvoie : bool (False if the class is locked or if a value is not conform)

#### `get_period`

```python
get_period()
```

```text
get the period shown: the one chosen by the program, or the one of the points
```

Renvoie : tuple (beginning, end) (None if there is nothing to show)

#### `get_visible_points`

```python
get_visible_points()
```

```text
get the points which are in the period shown
```

Renvoie : list(dict)

#### `get_point_time`

```python
get_point_time(point: dict)
```

```text
get the moment where a point is drawn: the middle of its duration, never after the end of the period
```

Renvoie : int or float

#### `get_chosen_point`

```python
get_chosen_point()
```

```text
get the point chosen with the finger
```

Renvoie : dict (None if nothing is chosen)

#### `choose_time`

```python
choose_time(chosenTime)
```

```text
choose the point which contains a moment, or the nearest one if the moment is in a hole
```

Renvoie : bool (False if the class is locked or if there is no point)

#### `get_point_text`

```python
get_point_text(point: dict)
```

```text
get the text of a point: its value, its limits if they are different, and its date
```

Renvoie : str

#### `get_curve_area`

```python
get_curve_area(width, height, marks: list)
```

```text
get the place of the curve: the values are on its left, the dates under it, and the chosen point over it
```

Renvoie : tuple

#### `get_value_text`

```python
get_value_text(text: str)
```

```text
add the unit to a value written on the left of the curve
```

Renvoie : str

#### `get_text_width`

```python
get_text_width(text: str)
```

```text
get the place taken by a small text
```

Renvoie : int or float

#### `get_place`

```python
get_place(area: tuple, limits: tuple, pointTime, value)
```

```text
calculate the place of a value in the area of the curve
```

Renvoie : list (\[x, y\], in percentage of the area)

#### `place_value_marks`

```python
place_value_marks(area: tuple, marks: list)
```

```text
place the horizontal lines and their values, a small curve has fewer of them
```

Renvoie : None

#### `place_date_marks`

```python
place_date_marks(area: tuple, elementWidth)
```

```text
place the dates under the curve: a date which has no place is not written
```

Renvoie : None

#### `place_curve`

```python
place_curve(area: tuple, limits: tuple, points: list)
```

```text
give the lines to the curve: a new line begins after each hole
```

Renvoie : None

#### `place_chosen_point`

```python
place_chosen_point(area: tuple, limits: tuple, elementWidth)
```

```text
place the vertical line, the circle and the text of the chosen point, its text stays in the element
```

Renvoie : None

#### `choose_point`

```python
choose_point(point: tuple)
```

```text
choose the point of the curve which is under the finger
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `get_change_value`, `receive_change`, `on_press`, `on_drag`, `on_release`, `on_tap`, `update`, `to_dict`, `from_dict`

## CurvePart

Fichier : [`classes/graphics/elements/parts/curvePart.py`](../../../classes/graphics/elements/parts/curvePart.py) · Hérite de : `GraphicPart`

```text
part which draws the lines of a curve, and pale areas behind them:

    the points are in percentage of the area: [0, 0] is the left top corner, [100, 100] the right bottom one
    a line with only one point is a small circle

    example: two lines separated by a hole
        self.add_part("curve", "CurvePart", partLines=[[[0, 50], [20, 40]], [[60, 30], [100, 80]]], partColor="accent")
```

**Paramètres de création ajoutés par cette classe**

- `partLines: list = None`
- `partAreas: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `partLines` | oui | lines, each one is a list of \[x, y\] in percentage of the area (list) |
| `partAreas` | oui | areas filled behind the lines, each one is the list of its corners (list) |

**Méthodes ajoutées par cette classe**

#### `get_places`

```python
get_places(line: list)
```

```text
calculate the places of the points of a line in the element
```

Renvoie : list of (x, y), in pixels

**Méthodes de ses mères réécrites par cette classe** : `draw_part`, `update`, `to_dict`, `from_dict`

## Gauge

Fichier : [`classes/graphics/elements/displays/gauges/gauge.py`](../../../classes/graphics/elements/displays/gauges/gauge.py) · Hérite de : `GraphicDisplay`

```text
class mother of the gauges: a value between a minimum and a maximum:

    displayText is the name of the value (example: "Processor")
    the color changes when the value is high if gaugeHasLevels is True, see get_level_color of the GraphicTheme
```

**Paramètres de création ajoutés par cette classe**

- `gaugeValue: float = 0`
- `gaugeMinimum: float = 0`
- `gaugeMaximum: float = 100`
- `gaugeUnit: str = '%'`
- `gaugeColor: str = 'accent'`
- `gaugeHasLevels: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `gaugeValue` | oui | value shown (float) |
| `gaugeMinimum` | oui | smallest value (float) |
| `gaugeMaximum` | oui | biggest value (float) |
| `gaugeUnit` | oui | unit written after the value (str) |
| `gaugeColor` | oui | color of the gauge (str) |
| `gaugeHasLevels` | oui | allow to change the color when the value is high (example: usage of a disk) (bool) |

**Méthodes ajoutées par cette classe**

#### `get_percentage`

```python
get_percentage()
```

```text
get the place of the value between the minimum and the maximum
```

Renvoie : float (from 0 to 100, 0 if the maximum is not bigger than the minimum)

#### `get_value_text`

```python
get_value_text()
```

```text
get the value with its unit, without useless decimal
```

Renvoie : str

#### `get_value_color`

```python
get_value_color()
```

```text
get the color of the gauge now
```

Renvoie : str

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## GraphicWindow

Fichier : [`classes/graphics/elements/containers/graphicWindow.py`](../../../classes/graphics/elements/containers/graphicWindow.py) · Hérite de : `GraphicContainer`

```text
window of a program: a container without parent:

    example of use:
        window = GraphicWindow(windowTitle="House", containerColumns=2, readOnly=False)
        window.add_element(Card(elementName="light", cardTitle="Light", readOnly=False))
        window.open()
        QtTool.run_application()

    in an application, the window is created by GraphicApplication

    the window adapts itself to all the screens (phone, tablet, television...):
        - the letters, margins and buttons are bigger on a big screen
        - if the columns become too narrow, there are fewer columns
        - if the rows become too low, the content is higher than the window, and the finger scrolls it
    (only one window at a time: the scale is the same for all the elements of the program)
```

**Paramètres de création ajoutés par cette classe**

- `windowTitle: str = ''`
- `windowWidth: int = 1280`
- `windowHeight: int = 800`
- `windowIsFullScreen: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `windowTitle` | oui | title of the window (str) |
| `windowWidth` | oui | width at the opening, in pixels (never more than the screen) (int) |
| `windowHeight` | oui | height at the opening, in pixels (never more than the screen) (int) |
| `windowIsFullScreen` | oui | allow to use all the screen (example: tablet on a wall) (bool) |

**Méthodes ajoutées par cette classe**

#### `open`

```python
open()
```

```text
create the window with all its elements, then show it
```

Renvoie : bool (False if Qt is not installed, or if there is no screen)

#### `close`

```python
close()
```

```text
close the window, open can show it again
```

Renvoie : bool (False if the window is not opened)

#### `set_close_method`

```python
set_close_method(closeMethod)
```

```text
choose the method called when the window is closed, it receives nothing
(None: nothing is called)
```

Renvoie : bool (False if the value is not a method)

#### `on_close`

```python
on_close()
```

```text
method called when the user or the program closes the window
```

Renvoie : None

#### `set_visitor_size`

```python
set_visitor_size(width, height)
```

```text
show the window in the browser of a visitor (see WebWindow), instead of a screen
(width, height: size of its screen; if isScrolledByBrowser is True, the window becomes as high as its content, and the browser scrolls it alone. Else it takes the size of the screen, and it scrolls itself)
```

Renvoie : bool (False if a size is not conform)

#### `get_visible_height`

```python
get_visible_height(height)
```

```text
get the height of the screen: the one of the window, except in the browser of a visitor
```

Renvoie : float (in pixels)

#### `get_visitor_layout`

```python
get_visitor_layout()
```

```text
know what the browser of a visitor must do when it scrolls the window
    - fixedWidth: width of the part on the left which does not move (example: a bar)
    - page: name of the page shown, the browser goes back to the top when it changes
    - isScrolled: allow to know if the browser scrolls the window, see isScrolledByBrowser
```

Renvoie : dict

#### `get_visitor_page`

```python
get_visitor_page(pageName: str)
```

```text
method used by get_visitor_layout for get the name of what is shown: a cover hides the page, and the browser must go back to the top for show it
```

Renvoie : str

#### `show_cover`

```python
show_cover(element: GraphicElement)
```

```text
show an element above all the window (example: LockScreen): the elements under it can not be touched, and the keyboard can not write in them
(a second cover takes the place of the first one)
```

Renvoie : bool (False if the value is not a graphic element, or if the window is not created)

#### `hide_cover`

```python
hide_cover()
```

```text
remove the cover: the window can be used again
```

Renvoie : bool (False if there is no cover)

#### `get_cover`

```python
get_cover()
```

```text
get the element shown above all the window
```

Renvoie : GraphicElement (None if there is no cover)

#### `get_covered_widgets`

```python
get_covered_widgets()
```

```text
get the widgets which can not be used under a cover, a daughter adds its own ones
```

Renvoie : list of QtDrawnWidget

#### `place_cover`

```python
place_cover()
```

```text
give all the window to the cover, called when the size changes
```

Renvoie : None

#### `show_keyboard`

```python
show_keyboard(keyboard: GraphicElement, field)
```

```text
show a keyboard at the bottom of the window (see VirtualKeyboard), the content goes up if the field is under it
(field: where the user writes, a QLineEdit of this window)
```

Renvoie : bool (False if a value is not conform, or if the window is not created)

#### `hide_keyboard`

```python
hide_keyboard()
```

```text
remove the keyboard: the content takes back its place
```

Renvoie : bool (False if there is no keyboard)

#### `get_keyboard`

```python
get_keyboard()
```

```text
get the keyboard shown at the bottom of the window
```

Renvoie : VirtualKeyboard (None if there is no keyboard)

#### `place_keyboard`

```python
place_keyboard()
```

```text
method used by on_resize for place the keyboard above all the elements, and move the content: the field is always visible
```

Renvoie : None

#### `set_arrow_method`

```python
set_arrow_method(arrowMethod)
```

```text
receive the arrows of the real keyboard: ARROW_LEFT, ARROW_RIGHT, ARROW_UP or ARROW_DOWN
(not the ones pressed in a text field, nor under a cover: a locked window receives nothing)
```

Renvoie : bool (False if the class is locked or if the value is not a method, None for remove it)

#### `receive_arrow`

```python
receive_arrow(arrow: str)
```

```text
method called when an arrow of the keyboard is pressed
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `on_resize`, `get_content_widget`, `set_content_height`, `get_content_size`, `get_content_area`, `build_widget`, `remove_widget`, `update_widget`, `update`, `to_dict`, `from_dict`

## HomeAutomationDeviceValueEditor

Fichier : [`classes/graphics/elements/containers/homeAutomationDeviceEditors/homeAutomationDeviceValueEditor.py`](../../../classes/graphics/elements/containers/homeAutomationDeviceEditors/homeAutomationDeviceValueEditor.py) · Hérite de : `GraphicContainer`

```text
line which shows a value of a device, with the element which changes it:

    on or off: SwitchButton
    list of choices: ChoiceInput
    color: ColorPicker
    number: Slider with two buttons, or NumberInput if the limits are unknown or too far
    text: TextInput, PasswordInput for a secret value
    value which is only read: its content

    example of use (only the brightness of a lamp):
        editor = HomeAutomationDeviceValueEditor(elementName="brightness", readOnly=False)
        editor.set_request_method(lambda key, content: manager.request_value(lamp.uuid, key, content))
        editor.show_value(lamp.get_value("brightness"))

    the order is only sent when the finger leaves the element, or with the button of a field: never during the movement
    the content asked is shown as long as the device did not confirm it
    a mod can choose another element for a value: see get_control_name and create_control

    (see HomeAutomationDeviceEditor for show all the values of a device)
```

**Méthodes ajoutées par cette classe**

#### `get_text` *(statique)*

```python
get_text(name: str, *values)
```

```text
get a text shown to the user, a daughter can write it again (example: other language)
(values: put in place of the {} of the text)
```

Renvoie : str

#### `get_word` *(statique)*

```python
get_word(word: str)
```

```text
get the text of a word written by the core or by a protocol (example: "brightness")
```

Renvoie : str (the word itself if it has no text)

#### `get_value_name`

```python
get_value_name()
```

```text
get the name of the value for the user
```

Renvoie : str

#### `get_content_text`

```python
get_content_text(content)
```

```text
write a content of the value for the user (example: "50 %")
```

Renvoie : str ("" for a color: the palette shows it)

#### `get_number_text` *(statique)*

```python
get_number_text(number: float)
```

```text
write a number without useless decimals
```

Renvoie : str (example: "21.5", "20" for 20.0)

#### `get_state_text`

```python
get_state_text()
```

```text
write what the user must know about the value, on the right of its name
```

Renvoie : str ("" if its element already shows everything)

#### `set_request_method`

```python
set_request_method(requestMethod)
```

```text
choose the method called when the user changes the value, it receives the key and the new content
(it returns False if the order is refused; None: nothing is called, all the orders are refused)
```

Renvoie : bool (False if the value is not a method)

#### `show_value`

```python
show_value(deviceValue: HomeAutomationDeviceValue, canBeChanged: bool = True)
```

```text
choose the value shown, and for show its new content: call it again at each change
(what the user is writing or choosing is never replaced)
    - canBeChanged: False if the device can not receive an order now
```

Renvoie : bool (True if the elements are not the same: the container must place them again)

#### `get_device_value`

```python
get_device_value()
```

```text
get the value shown
```

Renvoie : HomeAutomationDeviceValue (None if nothing is shown)

#### `get_content`

```python
get_content()
```

```text
get the content to show: the one asked by the user as long as the device did not confirm it
```

Renvoie : bool, int, float or str (None if it is unknown or secret)

#### `get_value_description`

```python
get_value_description()
```

```text
know if the elements must be created again: another kind of value, other choices, other limits...
```

Renvoie : list

#### `get_step`

```python
get_step()
```

```text
know how precise is the choice of a number: 1 if the device only speaks about integers, 0.1 or 0.01 for a temperature...
```

Renvoie : int or float

#### `has_slider`

```python
has_slider(value: HomeAutomationDeviceNumberValue)
```

```text
know if a finger can choose the number: the two limits are known, and there are not too many steps between them
```

Renvoie : bool

#### `round_number`

```python
round_number(number: float)
```

```text
put a number of the slider on a step, between the limits
```

Renvoie : int or float

#### `move_number`

```python
move_number(stepsCount: int)
```

```text
method called by the buttons - and +: the number moves of one step, then it is sent
```

Renvoie : bool (False if the order is refused)

#### `get_control_name`

```python
get_control_name(value: HomeAutomationDeviceValue)
```

```text
choose the element which changes a value, a mod can write it again
```

Renvoie : str (name of a class of element, "" if the value is only read)

#### `create_control`

```python
create_control(controlName: str, name: str)
```

```text
create the element which changes the value, a mod can write it again
    - controlName: name of its class, see get_control_name
    - name: name of the element
```

Renvoie : GraphicInput

#### `create_controls`

```python
create_controls()
```

```text
create the name of the value, its state, and the element which changes it
```

Renvoie : None

#### `update_controls`

```python
update_controls()
```

```text
show the content of the value, except in the element used by the user
(an element is only drawn again if something changes)
```

Renvoie : None

#### `show_content`

```python
show_content(control: GraphicElement, content)
```

```text
put a content in the element which changes the value
(None: the content is unknown or secret)
```

Renvoie : None

#### `get_own_name`

```python
get_own_name(name: str)
```

```text
write the name of an element of the line: it is different in each line
```

Renvoie : str

#### `get_own_element`

```python
get_own_element(name: str)
```

```text
get an element of the line: "name", "state", "control", "less", "more" or "send"
```

Renvoie : GraphicElement (None if the line does not have it)

#### `get_control`

```python
get_control()
```

```text
get the element which changes the value
```

Renvoie : GraphicInput (None if the value is only read)

#### `start_choice`

```python
start_choice(control: GraphicElement)
```

```text
method called when the finger arrives on the element: nothing is sent before its departure
```

Renvoie : None

#### `end_choice`

```python
end_choice(control: GraphicElement)
```

```text
method called when the finger leaves the element: the last content chosen is sent
```

Renvoie : None

#### `is_touched`

```python
is_touched()
```

```text
know if the finger is on the element
```

Renvoie : bool

#### `receive_content`

```python
receive_content(content)
```

```text
method called by the element when the user changes it
(without finger, in the widget of another program, the content is sent immediately)
```

Renvoie : None

#### `send_new_content`

```python
send_new_content()
```

```text
send the last content chosen by the user, one time
```

Renvoie : bool (False if there is nothing to send or if the order is refused)

#### `send_text`

```python
send_text()
```

```text
method called by the button of a field, or by the key Enter: its text is sent
(a refused text stays in the field: the user can correct it)
```

Renvoie : bool (False if the order is refused)

#### `send_content`

```python
send_content(content)
```

```text
give a content to the program, if the value accepts it
```

Renvoie : bool (False if the order is refused)

#### `get_lines_heights`

```python
get_lines_heights(width)
```

```text
know the height of the line of the name, and the height of the element under it
```

Renvoie : tuple (in pixels, 0: the element is on the line of the name)

**Méthodes de ses mères réécrites par cette classe** : `get_rows_count`, `place_elements`

## Label

Fichier : [`classes/graphics/elements/displays/label.py`](../../../classes/graphics/elements/displays/label.py) · Hérite de : `GraphicDisplay`

```text
text on one line:

    example of use:
        Label(elementName="title", displayText="Kitchen", labelSize="title", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `labelSize: str = 'text'`
- `labelColor: str = 'text'`
- `labelAlignment: str = 'left'`
- `labelIsBold: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `labelSize` | oui | name of the size of the letters in the theme (text, smallText, title, bigText) (str) |
| `labelColor` | oui | color of the text (str) |
| `labelAlignment` | oui | place of the text: left, center or right (str) |
| `labelIsBold` | oui | allow to know if the letters are bold (bool) |

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `update`, `to_dict`, `from_dict`

## LockScreen

Fichier : [`classes/graphics/elements/containers/lockScreen.py`](../../../classes/graphics/elements/containers/lockScreen.py) · Hérite de : `GraphicContainer`

```text
screen above a window when the session of its user is locked: the window is blurred, and the password or the PIN code is asked:

    example:
        lockScreen = LockScreen(elementName="lockScreen", lockUserName="tetrew", readOnly=False)
        lockScreen.set_blurred_widget(window.get_widget())
        lockScreen.set_lock_methods(askUnlock, askLeave)
        window.show_cover(lockScreen)

    only GraphicApplication checks the password: this class shows the screen and gives what the user writes
```

**Paramètres de création ajoutés par cette classe**

- `lockUserName: str = ''`
- `lockMessage: str = ''`
- `lockTexts: dict = None`
- `lockHasPin: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `lockUserName` | oui | name of the user whose session is locked (str) |
| `lockMessage` | oui | short text under the name, for example the reason of the lock or a refused password (str) |
| `lockTexts` | oui | texts of the fields and of the buttons: {"password", "pin", "unlock", "leave", "usePassword", "usePin"} (dict) |
| `lockHasPin` | oui | allow to know if the user can give its PIN code in place of its password (bool) |

**Méthodes ajoutées par cette classe**

#### `get_texts_names` *(statique)*

```python
get_texts_names()
```

```text
get the names of the texts of the screen
```

Renvoie : list(str)

#### `set_lock_methods`

```python
set_lock_methods(unlockMethod, leaveMethod=None, pinMethod=None)
```

```text
choose the methods called by the buttons
    - unlockMethod: receives the password written by the user
    - pinMethod: receives the PIN code written by the user
    - leaveMethod: receives nothing, for connect another user
```

Renvoie : bool (False if a value is not a method)

#### `set_blurred_widget`

```python
set_blurred_widget(widget)
```

```text
choose what is blurred behind the card, before the creation of the screen: only its blurred picture is kept
```

Renvoie : bool (False if the picture can not be created: the screen is then completely dark)

#### `show_message`

```python
show_message(text: str)
```

```text
change the text under the name: any thread can use it
```

Renvoie : bool (False if the class is locked or if the value is not a str)

#### `ask_unlock`

```python
ask_unlock()
```

```text
method called by the button, or by the key Enter: the password is erased from the screen and given to the program
```

Renvoie : None

#### `ask_leave`

```python
ask_leave()
```

```text
method called by the button which connects another user
```

Renvoie : None

#### `ask_pin_unlock`

```python
ask_pin_unlock(pin: str)
```

```text
method called by the PIN pad: the code is given to the program
```

Renvoie : None

#### `show_pin`

```python
show_pin(pinIsShown: bool = True)
```

```text
show the digits of the PIN code, or the password again
(the program only calls it if the user has a PIN code: the card then has a button for change)
```

Renvoie : bool (False if the class is locked or if the value is not conform)

#### `remove_pin`

```python
remove_pin()
```

```text
method used when the PIN code is not accepted anymore: only the password stays
```

Renvoie : bool (False if the class is locked)

#### `show_card`

```python
show_card()
```

```text
create the card again: what was written is forgotten
```

Renvoie : None

#### `give_focus`

```python
give_focus()
```

```text
give the keyboard to the password or to the PIN code: the user writes without touching it
```

Renvoie : bool (False if the element is not shown)

#### `create_card`

```python
create_card()
```

```text
create the card: the name, the message, the password or the PIN code, and the buttons
```

Renvoie : Card

#### `get_card_area`

```python
get_card_area(width, height)
```

```text
get the place of the card: in the center, smaller if the screen is too small
(in the browser of a visitor, the window is higher than the screen: the card stays in the part visible at the top)
```

Renvoie : tuple

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `draw_parts`, `place_parts`, `place_elements`, `create_widget`, `update`, `to_dict`, `from_dict`

## PinPad

Fichier : [`classes/graphics/elements/containers/pinPad.py`](../../../classes/graphics/elements/containers/pinPad.py) · Hérite de : `GraphicContainer`

```text
ten digits for write a PIN code with the finger:

    example:
        pinPad = PinPad(elementName="pin", pinText="Code PIN", readOnly=False)
        pinPad.set_pin_method(checkPin)
        card.add_element(pinPad)

    the digits are hidden and never saved, a real keyboard can write them too (the key Enter gives the code)
    only the program checks the code: this class gives what the user writes
```

**Paramètres de création ajoutés par cette classe**

- `pinText: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `pinText` | oui | pale text shown while the code is empty (str) |

**Méthodes ajoutées par cette classe**

#### `set_pin_method`

```python
set_pin_method(pinMethod)
```

```text
choose the method called by the key OK or by the key Enter, it receives the code
```

Renvoie : bool (False if the value is not a method)

#### `get_pin`

```python
get_pin()
```

```text
get the code written now
```

Renvoie : str

#### `clear_pin`

```python
clear_pin()
```

```text
erase the code from the screen
```

Renvoie : None

#### `give_pin`

```python
give_pin()
```

```text
method called by the key OK, or by the key Enter: the code is erased from the screen and given to the program
```

Renvoie : None

#### `press_key`

```python
press_key(key: str)
```

```text
method called when the user touches a key
```

Renvoie : None

#### `receive_text`

```python
receive_text(text: str)
```

```text
method called when a real keyboard writes in the field: only the digits are kept
```

Renvoie : None

#### `give_focus`

```python
give_focus()
```

```text
give the real keyboard to the code: the user writes without touching it
```

Renvoie : bool (False if the element is not shown)

#### `get_field`

```python
get_field()
```

```text
get the field which hides the code, it is created with the keys the first time
```

Renvoie : PasswordInput

#### `create_keys`

```python
create_keys()
```

```text
create the field above, then the keys
```

Renvoie : None

#### `create_key`

```python
create_key(key: str)
```

```text
method used by create_keys for create a digit, or a key with its icon or its text
```

Renvoie : KeyboardKey

**Méthodes de ses mères réécrites par cette classe** : `create_widget`, `update`, `to_dict`, `from_dict`

## SideBar

Fichier : [`classes/graphics/elements/containers/sideBar.py`](../../../classes/graphics/elements/containers/sideBar.py) · Hérite de : `GraphicContainer`

```text
thin bar of icons on the side of a window, one icon for each page:

    the bar is created and placed by PagedWindow
```

**Méthodes ajoutées par cette classe**

#### `set_pages`

```python
set_pages(pages: list, currentPage: str, changeMethod)
```

```text
create the button which hides the bar, and one button for each page which has an icon
(changeMethod: receives the name of the touched page, "" for the button which hides the bar)
```

Renvoie : None

#### `set_current_page`

```python
set_current_page(currentPage: str)
```

```text
light the button of the page shown
```

Renvoie : None

#### `set_page_text`

```python
set_page_text(name: str, text: str)
```

```text
write a short text under the icon of a page, for example a number of messages ("" for remove it)
```

Renvoie : bool (False if the page has no button)

**Méthodes de ses mères réécrites par cette classe** : `place_elements`

## SideBarHandle

Fichier : [`classes/graphics/elements/inputs/sideBarHandle.py`](../../../classes/graphics/elements/inputs/sideBarHandle.py) · Hérite de : `GraphicInput`

```text
small handle on the edge of a window: a touch, or a movement of the finger to the right, shows the hidden bar:

    all the edge receives the finger, not only the handle
```

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `on_tap`, `on_swipe`

## Slider

Fichier : [`classes/graphics/elements/inputs/slider.py`](../../../classes/graphics/elements/inputs/slider.py) · Hérite de : `GraphicInput`

```text
line where the user chooses a value with the finger:

    the changeMethod receives the new value, during the movement of the finger

    example of use:
        slider = Slider(elementName="volume", sliderMaximum=50, sliderValue=20, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `sliderValue: float = 0`
- `sliderMinimum: float = 0`
- `sliderMaximum: float = 100`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `sliderValue` | oui | value shown (float) |
| `sliderMinimum` | oui | smallest value (float) |
| `sliderMaximum` | oui | biggest value (float) |

**Méthodes ajoutées par cette classe**

#### `get_percentage`

```python
get_percentage()
```

```text
get the place of the value between the minimum and the maximum
```

Renvoie : float (from 0 to 100, 0 if the maximum is not bigger than the minimum)

#### `choose_value`

```python
choose_value(point: tuple)
```

```text
calculate the value under the finger, and give it to the program if it changed
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `get_change_value`, `receive_change`, `on_press`, `on_drag`, `on_release`, `on_tap`, `update`, `to_dict`, `from_dict`

## StatusLight

Fichier : [`classes/graphics/elements/displays/statusLight.py`](../../../classes/graphics/elements/displays/statusLight.py) · Hérite de : `GraphicDisplay`

```text
small light, with a text: state of a machine, of an application...:

    example of use:
        StatusLight(displayText="Raspberry connected", lightColor="good", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `lightColor: str = 'good'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `lightColor` | oui | color of the light (str) |

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `update`, `to_dict`, `from_dict`

## TextInput

Fichier : [`classes/graphics/elements/inputs/textInputs/textInput.py`](../../../classes/graphics/elements/inputs/textInputs/textInput.py) · Hérite de : `GraphicInput`

```text
field where the user writes a text on one line:

    the changeMethod receives the text at each change, only if it is accepted by check_input
    (on a touch screen without keyboard, the keyboard of the system must be opened)

    example of use:
        field = TextInput(elementName="city", inputText="Name of the city", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `inputValue: str = ''`
- `inputMaxLength: int = 1000`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `inputValue` | oui | text written in the field (str) |
| `inputMaxLength` | oui | maximum number of characters (int) |

**Méthodes ajoutées par cette classe**

#### `check_input`

```python
check_input(text: str)
```

```text
know if a text is accepted, written again by the daughters
```

Renvoie : bool

#### `receive_text`

```python
receive_text(text: str)
```

```text
method called by Qt when the user changes the text
```

Renvoie : None

#### `set_return_method`

```python
set_return_method(returnMethod)
```

```text
choose the method called when the user presses the key Enter in the field, it receives the element
```

Renvoie : bool (False if the value is not a method)

#### `receive_return`

```python
receive_return()
```

```text
method called by Qt when the user presses the key Enter in the field
```

Renvoie : None

#### `give_focus`

```python
give_focus()
```

```text
give the keyboard to the field: the user writes without touching it
```

Renvoie : bool (False if the element is not shown)

#### `get_input`

```python
get_input()
```

```text
get the value written by the user
```

Renvoie : str

#### `get_saved_value`

```python
get_saved_value()
```

```text
get the text written in to_dict and __str__
```

Renvoie : str

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `create_widget`, `remove_widget`, `update_widget`, `on_resize`, `get_change_value`, `receive_change`, `update`, `to_dict`, `from_dict`

## TextPart

Fichier : [`classes/graphics/elements/parts/textPart.py`](../../../classes/graphics/elements/parts/textPart.py) · Hérite de : `GraphicPart`

```text
part which shows a text on one line:

    example of use, in the create_parts of an element:
        self.add_part("text", "TextPart", partText="hello", partSize="title")
```

**Paramètres de création ajoutés par cette classe**

- `partText: str = ''`
- `partSize: str = 'text'`
- `partFont: str = 'text'`
- `partAlignment: str = 'left'`
- `partIsBold: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `partText` | oui | text shown (str) |
| `partSize` | oui | name of the size of the letters in the theme (text, smallText, title, bigText) (str) |
| `partFont` | oui | name of the font in the theme (text, title, icon) (str) |
| `partAlignment` | oui | place of the text in its area: left, center or right (str) |
| `partIsBold` | oui | allow to know if the letters are bold (bool) |

**Méthodes ajoutées par cette classe**

#### `get_letter_size`

```python
get_letter_size()
```

```text
get the size of the letters in pixels
```

Renvoie : int or float

**Méthodes de ses mères réécrites par cette classe** : `draw_part`, `update`, `to_dict`, `from_dict`

## TopPanel

Fichier : [`classes/graphics/elements/containers/topPanel.py`](../../../classes/graphics/elements/containers/topPanel.py) · Hérite de : `GraphicContainer`

```text
panel which comes from the top of the window, above the page: notifications, quick settings...:

    it is a cover of the window: the page under it becomes darker and can not be touched
    its sections are side by side, or one under the other on a narrow screen
    a touch outside, or the finger which pushes it up, closes it

    example of use:
        panel = TopPanel(elementName="topPanel", readOnly=False)
        panel.replace_elements([notificationsGrid, settingsGrid])
        panel.set_close_method(window.hide_cover)
        window.show_cover(panel)
        panel.open_panel()
```

**Méthodes ajoutées par cette classe**

#### `set_close_method`

```python
set_close_method(closeMethod)
```

```text
choose the method called when the panel has gone back up, it receives nothing (example: hide_cover of the window)
```

Renvoie : bool (False if the value is not a method)

#### `open_panel`

```python
open_panel()
```

```text
make the panel go down
```

Renvoie : None

#### `close_panel`

```python
close_panel()
```

```text
make the panel go up, then call the closeMethod
```

Renvoie : None

#### `end_closing`

```python
end_closing()
```

```text
method called when the panel is no longer visible
```

Renvoie : None

#### `move_to`

```python
move_to(visiblePart, endMethod=None)
```

```text
move the panel softly from its place
```

Renvoie : None

#### `get_visible_part`

```python
get_visible_part()
```

```text
know where the panel is
```

Renvoie : float (0: above the window, 1: completely opened)

#### `set_visible_part`

```python
set_visible_part(visiblePart)
```

```text
place the panel during its movement (visiblePart: from 0 to 1)
```

Renvoie : None

#### `get_panel_columns`

```python
get_panel_columns(width)
```

```text
know how many sections are side by side
```

Renvoie : int

#### `get_panel_width`

```python
get_panel_width(width)
```

```text
get the width of the panel, in the middle of a very large screen (width: of the window)
```

Renvoie : float (in pixels)

#### `get_sections_heights`

```python
get_sections_heights(width)
```

```text
get the height needed by each section (width: of the window)
```

Renvoie : list(float)

#### `get_section_height`

```python
get_section_height(element: GraphicElement, width)
```

```text
get the height needed by a section: a grid calculates it from its lines, another element gives its elementRows
```

Renvoie : float (in pixels)

#### `get_panel_height`

```python
get_panel_height(width, height)
```

```text
get the height of the panel: the one of its sections, never more than a part of the window
```

Renvoie : float (in pixels)

#### `is_on_section`

```python
is_on_section(point: tuple)
```

```text
know if a point of the panel is on one of its sections
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `place_elements`, `create_parts`, `place_parts`, `on_press`, `on_drag`, `on_release`, `on_tap`, `remove_widget`

## TopPanelHandle

Fichier : [`classes/graphics/elements/inputs/topPanelHandle.py`](../../../classes/graphics/elements/inputs/topPanelHandle.py) · Hérite de : `GraphicInput`

```text
small line at the top of the window: the finger pulls it down, or touches it, for open the panel:

    the changeMethod receives True one time by movement, see set_top_panel_method of PagedWindow
```

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `on_press`, `on_drag`, `on_release`, `on_tap`

## VirtualKeyboard

Fichier : [`classes/graphics/elements/containers/virtualKeyboard.py`](../../../classes/graphics/elements/containers/virtualKeyboard.py) · Hérite de : `GraphicContainer`

```text
keyboard drawn on a touch screen, for a user who has no real keyboard:

    example:
        keyboard = VirtualKeyboard(elementName="keyboard", keyboardLayout="azerty", readOnly=False)
        keyboard.set_hide_method(window.hide_keyboard)
        window.show_keyboard(keyboard, field)    # field: where the user writes, see QtTool.listen_text_fields

    GraphicApplication does all this work alone, see set_keyboard_mode
    the keyboard never keeps what the user writes: each character goes directly in the field
```

**Paramètres de création ajoutés par cette classe**

- `keyboardLayout: str = 'qwerty'`
- `keyboardPage: str = 'letters'`
- `keyboardIsUpper: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `keyboardLayout` | oui | name of the keyboard: azerty, qwerty, qwertz, or the one of a mod (str) |
| `keyboardPage` | oui | page shown: letters, symbols or numbers (str) |
| `keyboardIsUpper` | oui | allow to know if the next letter is a capital (bool) |

**Méthodes ajoutées par cette classe**

#### `set_field`

```python
set_field(field)
```

```text
choose where the keyboard writes: it shows the letters, or the digits if the field only receives a number
```

Renvoie : bool (False if the class is locked or if the value is not a field)

#### `get_field`

```python
get_field()
```

```text
get the field where the keyboard writes
```

Renvoie : QLineEdit (None if there is no field)

#### `set_hide_method`

```python
set_hide_method(hideMethod)
```

```text
choose the method called when the user hides the keyboard, it receives nothing
```

Renvoie : bool (False if the value is not a method)

#### `press_key`

```python
press_key(key: str)
```

```text
method called when the user touches a key: a character is written in the field, the other keys do their work
```

Renvoie : None

#### `press_accent`

```python
press_accent(accent: str)
```

```text
method called when the user touches an accent: it replaces the letter, already written when the finger arrived
```

Renvoie : None

#### `hold_key`

```python
hold_key(key: str)
```

```text
method called when the finger stays on a key: its accents take the place of the first row
```

Renvoie : None

#### `press_shift`

```python
press_shift()
```

```text
method called by the shift key: one capital, two fast touches keep the capitals, and another touch goes back
```

Renvoie : None

#### `press_return`

```python
press_return()
```

```text
method called by the key return: the same work as the key Enter, then the keyboard leaves if the user stays in the same field
```

Renvoie : None

#### `receive_key`

```python
receive_key(element, key: str)
```

```text
method called by each key: an accent or a normal key
```

Renvoie : None

#### `show_page`

```python
show_page(page: str)
```

```text
show the letters, the symbols or the numbers
```

Renvoie : bool (False if the class is locked or if the page is unknown)

#### `get_rows`

```python
get_rows()
```

```text
get the rows shown now: the accents take the place of the first row
```

Renvoie : list of rows (see KeyboardTool.get\_rows)

#### `update_keys`

```python
update_keys()
```

```text
give to each key its text: the keys are created one time, then they only change
```

Renvoie : None

#### `get_key`

```python
get_key(name: str)
```

```text
method used by update_keys for get a key from its name, it is created the first time
```

Renvoie : KeyboardKey

#### `update_key`

```python
update_key(element, key: str)
```

```text
method used by update_keys for give to a key its character, or the icon of its work
```

Renvoie : None

#### `get_keyboard_height`

```python
get_keyboard_height(height)
```

```text
method used by a window for know the height to give to the keyboard, never more than a part of the window
(height: of the window)
```

Renvoie : float (in pixels)

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `place_elements`, `create_widget`, `remove_widget`, `update`, `to_dict`, `from_dict`

## WindowCard

Fichier : [`classes/graphics/elements/inputs/windowCard.py`](../../../classes/graphics/elements/inputs/windowCard.py) · Hérite de : `GraphicInput`

```text
card of an opened window, as on a phone: a touch comes back to it, a push to the top closes it:

    inputText is the name of the window, set_picture and set_icon give what it shows
    the changeMethod receives WINDOW_CARD_OPEN after a touch, WINDOW_CARD_CLOSE when the card is pushed up or when its cross is touched
```

**Méthodes ajoutées par cette classe**

#### `set_picture`

```python
set_picture(picture)
```

```text
show what the window contains (picture: see read_picture of QtTool, None: only the icon)
```

Renvoie : None

#### `set_icon`

```python
set_icon(iconPath: str)
```

```text
choose the icon of the application, next to its name
```

Renvoie : None

#### `get_picture_area`

```python
get_picture_area(width, height)
```

```text
get the place of the picture, under the name
```

Renvoie : tuple (left, top, width, height)

#### `get_offset`

```python
get_offset()
```

```text
know how much the card is pushed up
```

Renvoie : float (in pixels, 0: the card is at its place)

#### `set_offset`

```python
set_offset(offset)
```

```text
push the card above its place (never under it)
```

Renvoie : None

#### `move_to`

```python
move_to(offset, endMethod=None)
```

```text
move the card softly from its place (endMethod: called at the end)
```

Renvoie : None

#### `close_card`

```python
close_card()
```

```text
make the card leave by the top, then ask to close the window
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `draw_parts`, `on_press`, `on_drag`, `on_release`, `on_tap`, `remove_widget`

## AlertBanner

Fichier : [`classes/graphics/elements/displays/banners/alertBanner.py`](../../../classes/graphics/elements/displays/banners/alertBanner.py) · Hérite de : `Banner`

```text
banner which shows an alert: its color depends on its level:

    example of use:
        AlertBanner(alertLevel="error", bannerTitle="Disk almost full", displayText="4 % free", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `alertLevel: str = 'warning'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `alertLevel` | oui | level of the alert: good, warning or error (str) |

**Méthodes de ses mères réécrites par cette classe** : `get_banner_color`, `update`, `to_dict`, `from_dict`

## ApplicationWidget

Fichier : [`classes/graphics/elements/containers/applicationWidget.py`](../../../classes/graphics/elements/containers/applicationWidget.py) · Hérite de : `Card`

```text
card which shows the widget of an application: the application stays in its own program:

    example of use:
        client = WidgetClient(applicationDirectory="applications/music", readOnly=False)
        client.start()
        card = ApplicationWidget(elementName="music", cardTitle="Music", waitingText="Music is stopped", readOnly=False)
        card.set_widget_client(client)

        # to call regularly, for example with the repeat method of GraphicApplication
        card.refresh()

    the application gives the description of its widget, the card creates the same elements
    when the user touches one of them, the application receives the change, see receive_change of GraphicInput
```

**Paramètres de création ajoutés par cette classe**

- `waitingText: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `waitingText` | oui | text shown when the application is stopped, or when it has no widget (str) |

**Méthodes ajoutées par cette classe**

#### `is_same_structure` *(statique)*

```python
is_same_structure(oldData: dict, newData: dict)
```

```text
know if two descriptions have the same elements: same names, same classes, same order
```

Renvoie : bool

#### `unlock_description` *(statique)*

```python
unlock_description(description: dict)
```

```text
get a description whose elements can be changed by the card
(an element locked by the application stays locked in the application: it refuses the changes)
```

Renvoie : dict

#### `set_widget_client`

```python
set_widget_client(widgetClient)
```

```text
choose the program whose widget is shown
```

Renvoie : None

#### `get_widget_client`

```python
get_widget_client()
```

```text
get the link with the application
```

Renvoie : WidgetClient (None if set\_widget\_client was not called)

#### `set_waiting_method`

```python
set_waiting_method(waitingMethod)
```

```text
choose the method called when the user touches waitingText, it receives the card (example: start the application)
```

Renvoie : bool (False if the value is not a method)

#### `refresh`

```python
refresh()
```

```text
show the last description given by the application, in the main thread of the program
```

Renvoie : bool (True if the card changed)

#### `show_description`

```python
show_description(description: dict)
```

```text
show the elements described by the application
(same elements: only the changed values are changed, a finger on a slider is not disturbed)
```

Renvoie : bool (False if the class is locked, or if the description is not conform: waitingText is then shown)

#### `replace_content`

```python
replace_content(description: dict)
```

```text
replace all the elements of the card
```

Renvoie : bool (False if the description is not conform)

#### `create_waiting_element`

```python
create_waiting_element()
```

```text
create the element shown when there is no widget: a text, or a button if the program can do something
```

Renvoie : GraphicElement

#### `listen_elements`

```python
listen_elements(container: GraphicContainer, path: list)
```

```text
give the touches of the user to the application
(path: names of the containers which contain the element)
```

Renvoie : None

#### `send_change`

```python
send_change(element: GraphicInput, path: list)
```

```text
method called when the user touches an element of the widget
```

Renvoie : None

#### `change_elements`

```python
change_elements(element: GraphicElement, data: dict)
```

```text
give to an element, and to those that it contains, their changed values
(an element just touched waits: the application does not know yet its last value, a slider would come back under the finger)
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## BarGauge

Fichier : [`classes/graphics/elements/displays/gauges/barGauge.py`](../../../classes/graphics/elements/displays/gauges/barGauge.py) · Hérite de : `Gauge`

```text
horizontal gauge, with its name on the left and its value on the right:

    example of use:
        BarGauge(elementName="disk", displayText="Disk", gaugeValue=80, gaugeHasLevels=True, readOnly=False)
```

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`

## BorderPart

Fichier : [`classes/graphics/elements/parts/borderPart.py`](../../../classes/graphics/elements/parts/borderPart.py) · Hérite de : `BackgroundPart`

```text
part which draws the border of an element:

    the theme chooses the decorations:
        option "border": thin line around the element
        option "corners": luminous corners, like the control panel of a spaceship
```

**Paramètres de création ajoutés par cette classe**

- `partIsForced: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `partIsForced` | oui | allow to draw the line even if the theme does not ask it (example: field with an error) (bool) |

**Méthodes ajoutées par cette classe**

#### `draw_corners`

```python
draw_corners(painter)
```

```text
draw the four luminous corners
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `draw_part`, `update`, `to_dict`, `from_dict`

## ColorLinePart

Fichier : [`classes/graphics/elements/parts/colorLinePart.py`](../../../classes/graphics/elements/parts/colorLinePart.py) · Hérite de : `BackgroundPart`

```text
part which draws a line whose color changes softly from the left (partColor) to the right (partSecondColor):

    example: brightness of a ColorPicker
```

**Méthodes de ses mères réécrites par cette classe** : `draw_part`

## ElementGrid

Fichier : [`classes/graphics/elements/containers/elementGrid.py`](../../../classes/graphics/elements/containers/elementGrid.py) · Hérite de : `Card`

```text
card of small elements: it takes more rows of the window if its elements need them:

    example of use (icons of the applications of the home page):
        grid = ElementGrid(elementName="applications", cardTitle="My applications", elementColumns=4, readOnly=False)
        grid.add_element(IconButton(elementName="music", inputText="Music", readOnly=False))
```

**Méthodes de ses mères réécrites par cette classe** : `get_rows_count`

## IconButton

Fichier : [`classes/graphics/elements/inputs/buttons/iconButton.py`](../../../classes/graphics/elements/inputs/buttons/iconButton.py) · Hérite de : `Button`

```text
button with an icon, above its text:

    without text, the icon takes all the place
    (example: icon of an application on the home page)
```

**Paramètres de création ajoutés par cette classe**

- `buttonIcon: str = ''`
- `buttonPicturePath: str = ''`
- `buttonIconColor: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `buttonIcon` | oui | character shown as an icon (str) |
| `buttonPicturePath` | oui | path of a picture, used in place of the character (str) |
| `buttonIconColor` | oui | color of the icon (empty: color of the text) (str) |

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `update`, `to_dict`, `from_dict`

## IconPart

Fichier : [`classes/graphics/elements/parts/iconPart.py`](../../../classes/graphics/elements/parts/iconPart.py) · Hérite de : `TextPart`

```text
part which shows an icon: a character, or a picture:

    examples:
        IconPart(partText="☀")                 (character: a sun)
        IconPart(partPicturePath="data/sun.png")    (file .png, .jpg...)
        IconPart(partPicturePath=GraphicElement.get_icon_path("moon"), partColor="accent")    (file .svg: it takes the color of the part)
```

**Paramètres de création ajoutés par cette classe**

- `partPicturePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `partPicturePath` | oui | path of a picture, used in place of the character (str) |

**Méthodes ajoutées par cette classe**

#### `get_picture_area`

```python
get_picture_area()
```

```text
get the biggest square in the center of the area: the picture keeps its shape
```

Renvoie : tuple

**Méthodes de ses mères réécrites par cette classe** : `draw_part`, `get_letter_size`, `update`, `to_dict`, `from_dict`

## LightPart

Fichier : [`classes/graphics/elements/parts/lightPart.py`](../../../classes/graphics/elements/parts/lightPart.py) · Hérite de : `BackgroundPart`

```text
part which draws a light in the center of an area:

    it is only drawn if the theme asks it: option "light"
```

**Méthodes de ses mères réécrites par cette classe** : `draw_part`

## MultipleChoiceInput

Fichier : [`classes/graphics/elements/inputs/multipleChoiceInput.py`](../../../classes/graphics/elements/inputs/multipleChoiceInput.py) · Hérite de : `ChoiceInput`

```text
list where the user chooses several values with the finger:

    each choice is a line, a second touch leaves it
    the changeMethod receives the list of the chosen values, in the order of the choices
    the element takes the number of rows that its choices need in a container with columns

    example of use:
        choices = [{"value": "a", "name": "1. Turn on the lamp"}, {"value": "b", "name": "2. Wait 5 s"}]
        choiceInput = MultipleChoiceInput(elementName="actions", inputChoices=choices, readOnly=False)
        choiceInput.set_change_method(lambda values: print(values))
```

**Paramètres de création ajoutés par cette classe**

- `chosenValues: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `chosenValues` | oui | values chosen by the user, a value which is not in the choices is ignored (list) |

**Méthodes ajoutées par cette classe**

#### `choose_values`

```python
choose_values(values: list)
```

```text
choose several values, the others are left, and give them to the program
```

Renvoie : bool (False if one of them is not one of the choices)

**Méthodes de ses mères réécrites par cette classe** : `is_chosen`, `choose_value`, `get_columns_count`, `get_change_value`, `receive_change`, `update`, `to_dict`, `from_dict`

## NumberInput

Fichier : [`classes/graphics/elements/inputs/textInputs/numberInput.py`](../../../classes/graphics/elements/inputs/textInputs/numberInput.py) · Hérite de : `TextInput`

```text
field where the user writes a number, with a comma or a point:

    the changeMethod receives the number, and nothing if the text is not a number between the minimum and the maximum: the border is then red
```

**Paramètres de création ajoutés par cette classe**

- `numberMinimum: float = -1000000`
- `numberMaximum: float = 1000000`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `numberMinimum` | oui | smallest number accepted (float) |
| `numberMaximum` | oui | biggest number accepted (float) |

**Méthodes ajoutées par cette classe**

#### `read_number` *(statique)*

```python
read_number(text: str)
```

```text
read a number in a text
```

Renvoie : float (None if the text is not a number)

**Méthodes de ses mères réécrites par cette classe** : `check_input`, `get_input`, `update`, `to_dict`, `from_dict`

## PagedWindow

Fichier : [`classes/graphics/elements/containers/pagedWindow.py`](../../../classes/graphics/elements/containers/pagedWindow.py) · Hérite de : `GraphicWindow`

```text
window with several pages, and a thin side bar for change the page:

    example of use:
        window = PagedWindow(windowTitle="House", readOnly=False)
        window.add_page("home", "⌂")
        window.add_page("settings", "⚙")
        window.add_page_element("home", Label(elementName="hello", displayText="Hello", readOnly=False))
        window.show_page("home")
        window.open()

    the user can hide the bar: the page takes all the width, and a small handle on the edge shows the bar again
    a page without icon is not in the bar, only the program shows it
```

**Paramètres de création ajoutés par cette classe**

- `windowPages: list = None`
- `windowPage: str = ''`
- `sideBarIsVisible: bool = True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `windowPages` | oui | pages of the window: name, icon, and names of the elements (list of dict) (list) |
| `windowPage` | oui | name of the page shown (str) |
| `sideBarIsVisible` | oui | allow to know if the side bar is shown (bool) |

**Méthodes ajoutées par cette classe**

#### `get_page`

```python
get_page(name: str)
```

```text
get the description of a page
```

Renvoie : dict (None if the name is unknown)

#### `add_page`

```python
add_page(name: str, icon: str = '')
```

```text
add a page, the first one is shown
(icon: character shown in the bar, "" for a page which is not in the bar)
```

Renvoie : bool (False if the class is locked, if a value is not conform or if the name is already used)

#### `add_page_element`

```python
add_page_element(pageName: str, element: GraphicElement)
```

```text
add an element in a page
```

Renvoie : bool (False if the page is unknown, or if the element is refused, see add\_element)

#### `clear_page`

```python
clear_page(pageName: str)
```

```text
remove all the elements of a page
```

Renvoie : bool (False if the class is locked or if the page is unknown)

#### `show_page`

```python
show_page(name: str)
```

```text
show a page from its beginning, the elements of the others are hidden
```

Renvoie : bool (False if the class is locked or if the page is unknown)

#### `set_page_method`

```python
set_page_method(pageMethod)
```

```text
choose the method called when the user changes the page or hides the bar, it receives nothing
(example: keep windowPage and sideBarIsVisible for the next start)
```

Renvoie : bool (False if the value is not a method)

#### `set_top_panel_method`

```python
set_top_panel_method(panelMethod)
```

```text
show a handle at the top of the window: the method is called when the user pulls it down, it receives nothing
(example: a method which shows a TopPanel; None: no handle)
```

Renvoie : bool (False if the value is not a method)

#### `set_hidden_pages`

```python
set_hidden_pages(names: list)
```

```text
remove the buttons of some pages of the bar, for example the ones that the user is not allowed to open (the other pages have a button)
```

Renvoie : bool (False if the value is not a list of str)

#### `show_side_bar`

```python
show_side_bar(isVisible: bool = True)
```

```text
show or hide the bar: the page takes the free place
```

Renvoie : bool (False if the class is locked or if the value is not a bool)

#### `set_page_text`

```python
set_page_text(name: str, text: str)
```

```text
write a short text under the icon of a page in the bar, for example a number of messages ("" for remove it)
```

Renvoie : bool (False if the window is not created, or if the page is not in the bar)

#### `receive_page`

```python
receive_page(name: str)
```

```text
method called when the user touches a button of the bar
```

Renvoie : None

#### `receive_handle`

```python
receive_handle(isVisible: bool)
```

```text
method called when the user touches the handle of the hidden bar
```

Renvoie : None

#### `update_side_bar`

```python
update_side_bar()
```

```text
give the pages to the bar
```

Renvoie : None

#### `place_side_bar`

```python
place_side_bar(width, height)
```

```text
method used by on_resize for place the bar, or its handle if it is hidden
(width, height: visible size of the window)
```

Renvoie : tuple (width taken on the left, height taken at the bottom)

#### `place_top_handle`

```python
place_top_handle(width)
```

```text
method used by on_resize for place the handle of the top panel, above the page
(width: of the window)
```

Renvoie : None

#### `create_side_bar`

```python
create_side_bar()
```

```text
method used by create_widget for create the bar, written again by a window which has another bar
```

Renvoie : SideBar

**Méthodes de ses mères réécrites par cette classe** : `remove_element`, `on_resize`, `get_covered_widgets`, `get_content_size`, `get_visitor_layout`, `create_widget`, `remove_widget`, `redraw_all`, `update`, `to_dict`, `from_dict`

## PasswordInput

Fichier : [`classes/graphics/elements/inputs/textInputs/passwordInput.py`](../../../classes/graphics/elements/inputs/textInputs/passwordInput.py) · Hérite de : `TextInput`

```text
field where the user writes a password: the characters are replaced by points:

    the password is never saved: to_dict and __str__ give an empty text, only get_input gives it
```

**Méthodes de ses mères réécrites par cette classe** : `get_saved_value`

## RoundGauge

Fichier : [`classes/graphics/elements/displays/gauges/roundGauge.py`](../../../classes/graphics/elements/displays/gauges/roundGauge.py) · Hérite de : `Gauge`

```text
round gauge, with the value in its center:

    example of use:
        RoundGauge(elementName="processor", displayText="Processor", gaugeValue=42, gaugeHasLevels=True, readOnly=False)
```

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`

## ShadowPart

Fichier : [`classes/graphics/elements/parts/shadowPart.py`](../../../classes/graphics/elements/parts/shadowPart.py) · Hérite de : `BackgroundPart`

```text
part which draws a soft shadow around an area:

    it is only drawn if the theme asks it: option "shadow"
```

**Méthodes de ses mères réécrites par cette classe** : `draw_part`

## SwitchButton

Fichier : [`classes/graphics/elements/inputs/buttons/switchButton.py`](../../../classes/graphics/elements/inputs/buttons/switchButton.py) · Hérite de : `Button`

```text
switch: a text, and a button which stays on or off:

    the changeMethod receives True or False

    example of use:
        switch = SwitchButton(elementName="light", inputText="Light", switchIsOn=True, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `switchIsOn: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `switchIsOn` | oui | state of the switch (bool) |

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `get_change_value`, `receive_change`, `on_tap`, `update`, `to_dict`, `from_dict`

## TaskBar

Fichier : [`classes/graphics/elements/containers/taskBar.py`](../../../classes/graphics/elements/containers/taskBar.py) · Hérite de : `SideBar`

```text
floating bar with the pages of a window and the shortcuts chosen by the user:

    order of the buttons: the pages, a line, the shortcuts, the pages of the place "middle", then at the end of the bar the pages of the place "end"

    a long touch on a shortcut moves it, a quick movement to the edge hides the bar

    the bar is created and placed by TaskBarWindow
```

**Paramètres de création ajoutés par cette classe**

- `barSide: str = 'left'`
- `barAlignment: str = 'start'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `barSide` | oui | side of the window where the bar is: left or bottom (str) |
| `barAlignment` | oui | place of the pages and of the shortcuts in the bar: start (left, or top on the side of the window), center or end (str) |

**Méthodes ajoutées par cette classe**

#### `get_icon_values` *(statique)*

```python
get_icon_values(icon: str)
```

```text
know how a button shows an icon: a vector picture, or a character
```

Renvoie : dict (attributes of IconButton)

#### `set_page_place`

```python
set_page_place(name: str, place: str)
```

```text
choose where the button of a page is: "start", "middle" (after the shortcuts) or "end" (end of the bar)
```

Renvoie : bool (False if the place is unknown)

#### `create_button`

```python
create_button(name: str, icon: str)
```

```text
create a button of the bar: a quick movement to the edge of the window hides the bar
```

Renvoie : TaskBarButton

#### `hide_from_side`

```python
hide_from_side(side: str)
```

```text
method called after a quick movement on a button: the bar only disappears by its own edge
```

Renvoie : None

#### `set_shortcuts`

```python
set_shortcuts(shortcuts: list, touchMethod, informationsMethod=None)
```

```text
show the shortcuts of the user, in the order of the list, in place of the old ones
    - shortcuts: see check_shortcut_conformity
    - touchMethod: receives the name of the touched shortcut
    - informationsMethod: receives the name of the shortcut after a long touch (None: nothing)
```

Renvoie : bool (False if a shortcut is not conform or if a name is used two times: the bar does not change)

#### `get_shortcuts_names`

```python
get_shortcuts_names()
```

```text
get the names of the shortcuts, in the order of the bar
```

Renvoie : list of str

#### `set_shortcut_state`

```python
set_shortcut_state(name: str, isRunning: bool)
```

```text
show or hide the green light of a shortcut
```

Renvoie : bool (False if the shortcut is unknown)

#### `set_order_method`

```python
set_order_method(orderMethod)
```

```text
choose the method called when the user has moved a shortcut: it receives the names in their new order
```

Renvoie : bool (False if the value is not a method)

#### `move_shortcut`

```python
move_shortcut(button: GraphicElement, point)
```

```text
method called when the user moves a shortcut: its button follows the finger, the other ones leave it their place
(point: place of the finger in the button, None at the end of the movement)
```

Renvoie : None

#### `change_order`

```python
change_order(names: list)
```

```text
method used by move_shortcut for change the order of the buttons of the shortcuts
```

Renvoie : None

#### `get_places`

```python
get_places()
```

```text
know where each button goes
```

Renvoie : dict ({place: list of names}, the places are "start", "shortcuts", "middle" and "end")

#### `get_first_position`

```python
get_first_position(length, margin, step, endCount: int, lineSpace)
```

```text
method used by place_elements for know where the group of the pages and of the shortcuts begins, see barAlignment
    - length: of the bar
    - step: size of a button with the space after it
    - endCount: number of pages placed at the end of the bar, the group stays before them
```

Renvoie : float (in pixels)

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `set_pages`, `set_page_text`, `place_elements`, `update`, `to_dict`, `from_dict`

## HomeAutomationDeviceEditor

Fichier : [`classes/graphics/elements/containers/homeAutomationDeviceEditors/homeAutomationDeviceEditor.py`](../../../classes/graphics/elements/containers/homeAutomationDeviceEditors/homeAutomationDeviceEditor.py) · Hérite de : `ElementGrid`

```text
card where the user sees and changes all the values of a device, each one with the right element (switch, slider, palette, list...):

    example of use:
        editor = HomeAutomationDeviceEditor(elementName="device", elementColumns=2, readOnly=False)
        editor.set_request_method(manager.request_value)
        editor.set_update_method(manager.update_device)
        editor.set_places(domicile.domicilePlaces)
        editor.set_place_method(window.place_elements)
        window.add_element(editor)
        editor.show_device(lamp)

    call show_device again at each event of the device (any thread can do it): only what changed is drawn again
    what the user is choosing or writing is never replaced, and the order is only sent at the end of the movement

    the user only changes what it is allowed to change: editor.set_right_method(application.is_allowed), see UserRightManager
    the editor never speaks to the device: the manager checks the order, and its protocol sends it
    a button shows all the settings: name, place, role... and the advanced values
    a device with several parts shows the values of each part

    (see HomeAutomationDeviceValueEditor for the line of one value)
```

**Paramètres de création ajoutés par cette classe**

- `editorIsComplete: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `editorIsComplete` | oui | allow to know if all the settings are shown: the attributes of the device (name, place...) and its advanced values (bool) |

**Méthodes ajoutées par cette classe**

#### `set_request_method`

```python
set_request_method(requestMethod)
```

```text
choose the method called when the user changes a value: it receives the uuid of the device, the key and the new content
(example: request_value of HomeAutomationDeviceManager; it returns False if the order is refused)
```

Renvoie : bool (False if the value is not a method)

#### `set_update_method`

```python
set_update_method(updateMethod)
```

```text
choose the method called when the user changes an attribute (name, place...): it receives the uuid of the device and {name of the attribute: new content}
(example: update_device of HomeAutomationDeviceManager; None: the attributes are not shown)
```

Renvoie : bool (False if the value is not a method)

#### `set_right_method`

```python
set_right_method(rightMethod)
```

```text
choose the method which says if the user has a right: it receives the name of the right
(example: is_allowed of the application; None: the user can change everything. It must answer True, another answer is a refusal)
```

Renvoie : bool (False if the value is not a method)

#### `set_place_method`

```python
set_place_method(placeMethod)
```

```text
choose the method called when the editor needs more or fewer rows: the window must place its elements again
(example: place_elements of GraphicWindow)
```

Renvoie : bool (False if the value is not a method)

#### `set_places`

```python
set_places(places: list)
```

```text
choose the places proposed for the device (example: domicilePlaces of its domicile)
(None: the editor does not propose to move the device)
```

Renvoie : bool (False if the value is not a list)

#### `show_device`

```python
show_device(device: HomeAutomationDevice)
```

```text
choose the device shown, and for show its new values: call it again at each event of the device, any thread can do it
(None: no device is shown)
```

Renvoie : bool (False if the class is locked or if the value is not a device)

#### `get_device`

```python
get_device()
```

```text
get the device shown
```

Renvoie : HomeAutomationDevice (None if nothing is shown)

#### `get_shown_values`

```python
get_shown_values(device: HomeAutomationDevice)
```

```text
choose the values of a device to show and their order, a mod can write it again
(first the values that the user can change, then the ones which are only read, the attributes, and the advanced values)
```

Renvoie : list (tuples (value, True if it is an attribute of the device))

#### `has_hidden_values`

```python
has_hidden_values()
```

```text
know if the button which shows all the settings is useful
```

Renvoie : bool

#### `request_value`

```python
request_value(deviceUuid: str, key: str, content)
```

```text
method called by the line of a value when the user changes it: the order is given to the program
```

Renvoie : bool (False if the order is refused)

#### `change_attribute`

```python
change_attribute(deviceUuid: str, attributeName: str, content)
```

```text
method called by the line of an attribute when the user changes it: the change is given to the program
```

Renvoie : bool (False if the change is refused)

#### `refresh`

```python
refresh()
```

```text
show the values of the device: the lines which already exist are kept, only their content changes
```

Renvoie : None

#### `get_lines`

```python
get_lines()
```

```text
get all the values of the device and of its parts, in the order of the lines
```

Renvoie : list (tuples (device, value, True if it is an attribute of the device))

#### `get_line_method`

```python
get_line_method(deviceUuid: str, isAttribute: bool)
```

```text
get the method called by a line when the user changes it
```

Renvoie : method (it receives the key and the new content)

#### `get_shown_device`

```python
get_shown_device(deviceUuid: str)
```

```text
find the device of a line: the device shown or one of its parts
```

Renvoie : HomeAutomationDevice (None if another device is shown now)

#### `is_allowed`

```python
is_allowed(device: HomeAutomationDevice, isAttribute: bool)
```

```text
know if the user has the right to change a line: the right depends on the device, its name and its place need another right
```

Renvoie : bool

#### `can_be_changed`

```python
can_be_changed(device: HomeAutomationDevice, isAttribute: bool)
```

```text
know if the user can change a line now: an attribute is only in senna, a value needs a device which answers
```

Renvoie : bool

#### `get_state_elements`

```python
get_state_elements(oldElements: dict)
```

```text
get the line which explains why the device can not receive an order
```

Renvoie : list (\[\] if the device can receive an order)

#### `get_label`

```python
get_label(oldElements: dict, name: str, text: str, color: str)
```

```text
get a line of text which takes all the width: the old one is used again if it exists
```

Renvoie : Label

#### `get_all_values_switch`

```python
get_all_values_switch(oldElements: dict)
```

```text
get the button which shows all the settings, always at the same place: above the values
```

Renvoie : list (\[\] if nothing is hidden)

#### `get_page_buttons`

```python
get_page_buttons(oldElements: dict, pagesCount: int)
```

```text
get the buttons under the values, when they are on several pages
```

Renvoie : list of GraphicElement

#### `change_page`

```python
change_page(step: int)
```

```text
method called by the buttons of the pages
```

Renvoie : None

#### `show_all_values`

```python
show_all_values(isComplete: bool)
```

```text
method called by the button which shows all the settings
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## KeyboardKey

Fichier : [`classes/graphics/elements/inputs/buttons/keyboardKey.py`](../../../classes/graphics/elements/inputs/buttons/keyboardKey.py) · Hérite de : `IconButton`

```text
key of a keyboard drawn on the screen:

    a letter is given as soon as the finger arrives: the user writes fast. The keys which change or hide the keyboard are given when the finger leaves
    the key erase is given again and again while the finger stays on it
    the key is created and placed by VirtualKeyboard
```

**Paramètres de création ajoutés par cette classe**

- `keyName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `keyName` | oui | character written by the key, or name of its work: shift, erase, return, hide, space, or the name of a page (str) |

**Méthodes ajoutées par cette classe**

#### `set_hold_method`

```python
set_hold_method(holdMethod)
```

```text
choose the method called when the finger stays on the key, it receives the name of the key
```

Renvoie : bool (False if the value is not a method)

#### `is_given_on_press`

```python
is_given_on_press()
```

```text
know if the key works as soon as the finger arrives: the keyboard changes or leaves with the other ones, and the finger must not stay on what is under it
```

Renvoie : bool

#### `give_key`

```python
give_key()
```

```text
give the name of the key to the keyboard
```

Renvoie : None

#### `stop_repeat`

```python
stop_repeat()
```

```text
stop the key erase when the finger leaves
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `place_parts`, `get_background_color`, `on_press`, `on_release`, `on_tap`, `on_long_press`, `remove_widget`, `update`, `to_dict`, `from_dict`

## MeasureHistoryCard

Fichier : [`classes/graphics/elements/containers/measureHistoryCard.py`](../../../classes/graphics/elements/containers/measureHistoryCard.py) · Hérite de : `ElementGrid`

```text
card which shows the past of a sensor or of a room: the curve of a measure, its last value, its minimum, its average and its maximum:

    the user chooses the measure (temperature, humidity...) and the period, and touches the curve for read the value of a moment

    example of use:
        card = MeasureHistoryCard(elementName="history", elementColumns=2, readOnly=False)
        card.set_history_manager(historyManager)
        card.set_place_method(window.place_elements)
        window.add_element(card)
        card.show_place(room.placeId, room.placeName)

    while it is shown, the card reads the new measures by itself
    the card knows nothing of the home automation: a source can be a sensor, but also a program
```

**Méthodes ajoutées par cette classe**

#### `get_text` *(statique)*

```python
get_text(name: str, *values)
```

```text
get a text shown to the user, a daughter can write it again (example: other language)
(values: put in place of the {} of the text)
```

Renvoie : str

#### `get_measure_text` *(statique)*

```python
get_measure_text(measureType: str)
```

```text
get the name of a measure for the user, a daughter can write it again: a type unknown by the core is shown as it is
```

Renvoie : str

#### `get_periods` *(statique)*

```python
get_periods()
```

```text
get the periods proposed to the user, a daughter can write it again
```

Renvoie : list of {"value": duration in seconds, "name": text}

#### `set_history_manager`

```python
set_history_manager(historyManager: MeasureHistoryManager)
```

```text
choose the history read by the card
```

Renvoie : bool (False if the value is not a MeasureHistoryManager)

#### `set_place_method`

```python
set_place_method(placeMethod)
```

```text
choose the method called when the card needs more or fewer rows: the window must place its elements again
(example: place_elements of GraphicWindow)
```

Renvoie : bool (False if the value is not a method)

#### `show_source`

```python
show_source(sourceId: str, name: str = '')
```

```text
show the history of a source (example: uuid of a sensor), any thread can do it
(name: written in the title)
```

Renvoie : bool (False if the class is locked or if a value is not conform)

#### `show_place`

```python
show_place(placeId: str, name: str = '')
```

```text
show the history of a room or of an exterior, calculated from its sensors, any thread can do it
(name: written in the title)
```

Renvoie : bool (False if the class is locked or if a value is not conform)

#### `show_history`

```python
show_history(sourceId: str, placeId: str, name: str)
```

```text
method used by show_source and show_place for choose what is shown: the measure and the period chosen by the user stay chosen
```

Renvoie : bool (False if the class is locked or if a value is not conform)

#### `get_measures`

```python
get_measures()
```

```text
get the measures of the source or of the place: the ones known by the core first, in the order of their texts
```

Renvoie : list(str)

#### `get_measure_type`

```python
get_measure_type()
```

```text
get the measure shown: the one chosen by the user, or the first one
```

Renvoie : str ("" if nothing was measured)

#### `get_period`

```python
get_period()
```

```text
get the duration of the period shown: the one chosen by the user, or the first one
```

Renvoie : int (in seconds)

#### `read_history`

```python
read_history(measureType: str, endTime, duration)
```

```text
read a period in the history
```

Renvoie : MeasureHistory (None if it can not be read)

#### `choose_measure`

```python
choose_measure(measureType: str)
```

```text
show another measure, called when the user touches its name
```

Renvoie : bool (False if the class is locked or if the measure is unknown)

#### `choose_period`

```python
choose_period(period: int)
```

```text
show another period, called when the user touches its name
(period: duration in seconds, one of get_periods)
```

Renvoie : bool (False if the class is locked or if the period is not proposed)

#### `refresh_if_needed`

```python
refresh_if_needed()
```

```text
method called by the timer: a hidden card reads nothing, and a long period, which moves slowly, is not read each time
```

Renvoie : None

#### `refresh`

```python
refresh()
```

```text
read the history and show it: the elements which already exist are kept, any thread can do it
```

Renvoie : bool (False if the class is locked)

#### `show_elements`

```python
show_elements()
```

```text
method used by refresh for put the title, the choices, the curve and the values in the card
```

Renvoie : None

#### `get_choices`

```python
get_choices(oldElements: dict, name: str, choices: list, chosenValue, method)
```

```text
get a list of choices: the old one is used again if it exists
```

Renvoie : ChoiceInput

#### `get_curve`

```python
get_curve(oldElements: dict, history: MeasureHistory, measures: list, endTime, period)
```

```text
get the curve: the old one is used again if it exists, without measure it explains why
```

Renvoie : Curve

#### `get_values_texts`

```python
get_values_texts(history: MeasureHistory, measureType: str, endTime, period)
```

```text
get the last value, the minimum, the average and the maximum of the period
```

Renvoie : dict ({name: text})

#### `get_label`

```python
get_label(oldElements: dict, name: str, text: str)
```

```text
get a line of text: the old one is used again if it exists
```

Renvoie : Label

**Méthodes de ses mères réécrites par cette classe** : `create_widget`, `remove_widget`, `get_columns_count`

## ScenarioActionsEditor

Fichier : [`classes/graphics/elements/containers/scenarioActionsEditor.py`](../../../classes/graphics/elements/containers/scenarioActionsEditor.py) · Hérite de : `ElementGrid`

```text
card where the user changes the actions of a scenario: the list in its order, and buttons for add, remove, raise and lower them:

    example of use:
        editor = ScenarioActionsEditor(elementName="actions", elementColumns=2, readOnly=False)
        editor.set_update_method(manager.update_scenario)
        editor.set_create_method(lambda: [WaitScenarioAction(waitScenarioActionDuration=5, readOnly=False)])
        editor.set_text_method(lambda action: "my text" if isinstance(action, MyAction) else "")
        editor.set_place_method(window.place_elements)
        window.add_element(editor)
        editor.show_scenario(scenario)

    call show_scenario again at each event of the scenario (any thread can do it): what the user has chosen stays chosen
    without scenario, the editor keeps the actions of a new one: get_actions gives them at its creation

    the editor knows nothing of the home automation: the program creates the actions and gives their texts,
    so the scenarios of the music, of the films... use the same editor

    several actions can be chosen: they are removed or moved together, with only one save
    the new actions go after the last chosen one, or at the end
```

**Méthodes ajoutées par cette classe**

#### `get_text` *(statique)*

```python
get_text(name: str, *values)
```

```text
get a text shown to the user, a daughter can write it again (example: other language)
(values: put in place of the {} of the text)
```

Renvoie : str

#### `get_action_text`

```python
get_action_text(action: ScenarioAction)
```

```text
get the text of an action: the one of the program, else its name, else its kind
(the content of an action is never shown by the editor: it can be the code of a door)
```

Renvoie : str

#### `get_message`

```python
get_message()
```

```text
get the line under the actions: why they can not be changed, the result of the last change, or what to do
```

Renvoie : str

#### `set_update_method`

```python
set_update_method(updateMethod)
```

```text
choose the method called when the user changes the actions: it receives the uuid of the scenario and {"scenarioActions": new list}
(example: update_scenario of ScenarioManager; it returns False if the change is refused)
```

Renvoie : bool (False if the value is not a method)

#### `set_create_method`

```python
set_create_method(createMethod)
```

```text
choose the method called by the button which adds: it returns the list of the new actions, [] if the choices of the user are not complete
(None: no button, the program uses add_actions)
```

Renvoie : bool (False if the value is not a method)

#### `set_text_method`

```python
set_text_method(textMethod)
```

```text
choose the method which gives the text of an action: it receives the action and returns "" if it does not know it
```

Renvoie : bool (False if the value is not a method)

#### `set_place_method`

```python
set_place_method(placeMethod)
```

```text
choose the method called when the editor needs more or fewer rows: the window must place its elements again
(example: place_elements of GraphicWindow)
```

Renvoie : bool (False if the value is not a method)

#### `show_scenario`

```python
show_scenario(scenario: Scenario = None)
```

```text
choose the scenario shown, and for show its new actions: call it again at each event of the scenario, any thread can do it
(None: the actions of a new scenario, they are kept when another scenario is shown)
```

Renvoie : bool (False if the class is locked or if the value is not a scenario)

#### `get_scenario`

```python
get_scenario()
```

```text
get the scenario shown
```

Renvoie : Scenario (None if it is a new one)

#### `get_actions`

```python
get_actions()
```

```text
get the actions shown, in their order
```

Renvoie : list(ScenarioAction)

#### `set_new_actions`

```python
set_new_actions(actions: list)
```

```text
choose the actions of the new scenario, example: [] when the program has created it with the old ones
```

Renvoie : bool (False if the class is locked or if an action is not good)

#### `can_be_changed`

```python
can_be_changed()
```

```text
know if the actions can be changed now: a scenario in progress keeps its actions until its end
```

Renvoie : bool

#### `get_chosen_actions`

```python
get_chosen_actions()
```

```text
get the actions chosen by the user, in the order of the scenario
```

Renvoie : list(ScenarioAction)

#### `choose_actions`

```python
choose_actions(actionsUuids: list)
```

```text
choose actions, the others are left, an unknown uuid is ignored
```

Renvoie : bool (False if the class is locked)

#### `choose_page_actions`

```python
choose_page_actions(actionsUuids: list)
```

```text
method called by the list when the user touches a line: the choices of the other pages stay
```

Renvoie : bool (False if the class is locked)

#### `choose_all_actions`

```python
choose_all_actions()
```

```text
method called by the button which chooses all the actions, or none if they are all chosen
```

Renvoie : bool (False if the class is locked)

#### `is_all_chosen`

```python
is_all_chosen()
```

```text
know if all the actions are chosen
```

Renvoie : bool

#### `change_actions`

```python
change_actions(actions: list, resultText: str)
```

```text
replace the actions: the ones of the scenario with the method of the program, or the ones of the new scenario
    - resultText: shown if it is done
```

Renvoie : bool (False if the change is refused)

#### `add_actions`

```python
add_actions(actions: list)
```

```text
add actions after the last chosen one, or at the end if nothing is chosen (after a chosen one, they become the chosen ones)
```

Renvoie : bool (False if the change is refused)

#### `add_created_actions`

```python
add_created_actions()
```

```text
method called by the button which adds: the program gives the actions
```

Renvoie : bool (False if there is nothing to add, or if the change is refused)

#### `remove_chosen_actions`

```python
remove_chosen_actions()
```

```text
method called by the button which removes the chosen actions
```

Renvoie : bool (False if nothing is chosen, or if the change is refused)

#### `move_chosen_actions`

```python
move_chosen_actions(isRaised: bool)
```

```text
method called by the buttons which raise and lower the chosen actions of one place
    - isRaised: True for raise them, False for lower them
```

Renvoie : bool (False if nothing can move, or if the change is refused)

#### `get_moved_actions` *(statique)*

```python
get_moved_actions(actions: list, chosenUuids: list, isRaised: bool)
```

```text
calculate the new order: each chosen action takes one place, the chosen ones stay in the same order
```

Renvoie : list(ScenarioAction)

#### `get_page_actions`

```python
get_page_actions()
```

```text
get the actions of the page shown
```

Renvoie : list(ScenarioAction)

#### `change_page`

```python
change_page(step: int)
```

```text
method called by the buttons of the pages
```

Renvoie : None

#### `show_action`

```python
show_action(actionUuid: str)
```

```text
show the page of an action, example: it was moved to the next page
```

Renvoie : None

#### `refresh`

```python
refresh()
```

```text
show the actions: the elements which already exist are kept, only their content changes
```

Renvoie : None

#### `get_actions_list`

```python
get_actions_list(oldElements: dict)
```

```text
get the list of the actions of the page, with their number in the scenario
```

Renvoie : tuple (MultipleChoiceInput, True if the number of lines changed)

#### `get_page_elements`

```python
get_page_elements(oldElements: dict, pagesCount: int)
```

```text
get the number of the page and its buttons, when the actions are on several pages
```

Renvoie : list of GraphicElement

#### `get_buttons`

```python
get_buttons(oldElements: dict)
```

```text
get the buttons which change the actions: a button is paler if it has nothing to do
```

Renvoie : list of Button

#### `get_button`

```python
get_button(oldElements: dict, name: str, method, isEnabled: bool)
```

```text
get a button: the old one is used again if it exists
```

Renvoie : Button

#### `get_label`

```python
get_label(oldElements: dict, name: str, text: str, columns: int)
```

```text
get a line of text: the old one is used again if it exists
```

Renvoie : Label

**Méthodes de ses mères réécrites par cette classe** : `get_columns_count`

## TaskBarButton

Fichier : [`classes/graphics/elements/inputs/buttons/taskBarButton.py`](../../../classes/graphics/elements/inputs/buttons/taskBarButton.py) · Hérite de : `IconButton`

```text
button of the task bar: a page, or a shortcut of the user:

    buttonIsMain: the page shown, its icon is luminous and a mark is on the edge of the bar
    the button is created and placed by TaskBar
```

**Paramètres de création ajoutés par cette classe**

- `buttonTileColor: str = ''`
- `buttonBadge: str = ''`
- `buttonIsRunning: bool = False`
- `buttonSide: str = 'left'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `buttonTileColor` | oui | color of the square behind the icon, for a shortcut (empty: no square) (str) |
| `buttonBadge` | oui | short text in a circle above the icon, for example a number of messages (empty: no circle) (str) |
| `buttonIsRunning` | oui | allow to know if the application of the shortcut is in progress: a green light is next to the icon (bool) |
| `buttonSide` | oui | side of the window where the bar is: the mark and the light change their place (str) |

**Méthodes ajoutées par cette classe**

#### `get_background_opacity`

```python
get_background_opacity()
```

```text
get the opacity of the square now: a page has only a light color, when it is shown or touched
```

Renvoie : int

#### `set_move_method`

```python
set_move_method(moveMethod)
```

```text
let the user move the button after a long touch
(moveMethod: receives the button and the point of the finger in the button, None at the end of the movement)
```

Renvoie : bool (False if the value is not a method)

**Méthodes de ses mères réécrites par cette classe** : `create_parts`, `place_parts`, `get_background_color`, `get_text_color`, `on_long_press`, `on_drag`, `on_release`, `update`, `to_dict`, `from_dict`

## TaskBarWindow

Fichier : [`classes/graphics/elements/containers/taskBarWindow.py`](../../../classes/graphics/elements/containers/taskBarWindow.py) · Hérite de : `PagedWindow`

```text
window with several pages and a floating task bar, where the user adds its own shortcuts:

    example:
        window = TaskBarWindow(windowTitle="senna", readOnly=False)
        window.add_page("home", GraphicElement.get_icon_path("house"))
        window.add_page("settings", GraphicElement.get_icon_path("settings"))
        window.set_page_place("settings", "end")
        window.set_shortcuts([{"name": "music", "icon": GraphicElement.get_icon_path("music"), "color": "#ff6b81", "isRunning": False}], openShortcut)

    the bar is on the left or at the bottom, on the screen and in the browser of a visitor
```

**Paramètres de création ajoutés par cette classe**

- `taskBarSide: str = 'left'`
- `taskBarAlignment: str = 'start'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `taskBarSide` | oui | side of the window where the task bar is: left or bottom (str) |
| `taskBarAlignment` | oui | place of the pages and of the shortcuts in the bar: start (left, or top on the side of the window), center or end (str) |

**Méthodes ajoutées par cette classe**

#### `get_task_bar_side`

```python
get_task_bar_side()
```

```text
get the side where the bar really is, a daughter can write it again
```

Renvoie : str

#### `set_task_bar_side`

```python
set_task_bar_side(side: str)
```

```text
move the bar to another side of the window
```

Renvoie : bool (False if the class is locked or if the side is unknown)

#### `set_task_bar_alignment`

```python
set_task_bar_alignment(alignment: str)
```

```text
move the pages and the shortcuts in the bar: "start", "center" or "end"
```

Renvoie : bool (False if the class is locked or if the alignment is unknown)

#### `set_page_place`

```python
set_page_place(name: str, place: str)
```

```text
choose where the button of a page is in the bar: "start", "middle" (after the shortcuts) or "end"
```

Renvoie : bool (False if the page or the place is unknown)

#### `set_shortcuts`

```python
set_shortcuts(shortcuts: list, touchMethod, orderMethod=None, informationsMethod=None)
```

```text
show the shortcuts of the user in the bar, before or after the opening of the window
    - shortcuts: [{"name", "icon", "color", "isRunning"}], see TaskBar
    - touchMethod, informationsMethod: receive the name of the shortcut, after a short or a long touch
    - orderMethod: receives the names in their new order, when the user has moved a shortcut
```

Renvoie : bool (False if a shortcut is not conform)

#### `give_shortcuts`

```python
give_shortcuts()
```

```text
give the last shortcuts to the bar
```

Renvoie : bool (False if a shortcut is not conform)

#### `get_task_bar`

```python
get_task_bar()
```

```text
get the bar, for change one of its buttons
```

Renvoie : TaskBar (None if the window is not created)

**Méthodes de ses mères réécrites par cette classe** : `place_side_bar`, `create_side_bar`, `create_widget`, `update`, `to_dict`, `from_dict`
