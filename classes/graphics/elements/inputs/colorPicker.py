"""extra import"""
import colorsys
import copy
import math

"""core imports"""
from globalValues import GRAPHIC_HANDLE_SIZE
from globalValues import GRAPHIC_PICKER_BORDER_COLOR
from globalValues import GRAPHIC_PICKER_COLOR
from globalValues import GRAPHIC_PICKER_COLORS
from globalValues import GRAPHIC_PICKER_DARK_BORDER_COLOR
from globalValues import GRAPHIC_PICKER_LIGHT_LIMIT
from globalValues import GRAPHIC_PICKER_LINE_SIZE
from globalValues import GRAPHIC_PICKER_MAX_COLORS
from globalValues import GRAPHIC_PICKER_RING_SIZE
from globalValues import GRAPHIC_PICKER_SPACE
from classes.graphics.elements.inputs.graphicInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of color picker"
BASIC_CLASS_DESCRIPTION = "palette where the user chooses a color with the finger"

class ColorPicker(GraphicInput):
    """
        palette where the user chooses a color with the finger or the mouse:

            a wheel with all the colors, a line for the brightness, and some ready colors
            the changeMethod receives the new color ("#ff8800"), during the movement of the finger

            example of use:
                picker = ColorPicker(elementName="lamp", pickerColor="#ff8800", elementRows=3, readOnly=False)
                picker.set_change_method(lambda color: print(color))

            a slow device (example: a light bulb) must only receive the last color, when the finger leaves the screen:
                picker.set_gesture_method(TOUCH_RELEASE, lambda picker: bulb.set_color(picker.pickerColor))

            heritage:
                MainClass
                GraphicElement
                GraphicInput

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                elementName: str
                elementArea: list
                elementColumns: int
                elementRows: int
                elementIsVisible: bool
                elementIsEnabled: bool
                inputText: str
                pickerColor: str
                pickerHasBrightness: bool
                pickerColors: list

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                color picker informations:
                    pickerColor: color chosen: #rrggbb (str)
                    pickerHasBrightness: allow to know if the line of the brightness is shown, without it the user only chooses bright colors (bool)
                    pickerColors: ready colors, chosen with only one touch, [] for show nothing (list of #rrggbb)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    inputText: text which explains the element to the user (str)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ColorPicker)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ColorPicker)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ColorPicker)

                check methods:
                    check_pickerColor_conformity: method used for check the pickerColor attribute conformity (return: bool)
                    check_pickerHasBrightness_conformity: method used for check the pickerHasBrightness attribute conformity (return: bool)
                    check_pickerColors_conformity: method used for check the pickerColors attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                color methods:
                    check_colors_conformity: method used for check if a value is a list of colors, not too long (static) (return: bool)
                    get_shade_from_color: method used for get the place of a color in the palette (static) (return: tuple ((hue, saturation, brightness), each one from 0 to 1))
                    get_color_from_shade: method used for get the color of a place of the palette (static) (return: str (#rrggbb))
                    is_light_color: method used for know if a color is light for the eyes (static) (return: bool)
                    get_shade: method used for get the place of the chosen color in the palette (return: tuple ((hue, saturation, brightness), each one from 0 to 1))
                    choose_shade: method used for choose a color from its place in the palette, and give it to the program if it changed (return: None)
                    choose_color: method used for choose a color, and give it to the program if it changed (return: None)

                parts methods:
                    create_parts: method used for create the wheel, the line, the ready colors and the circles which show the choice (return: None)
                    get_places: method used for calculate the places of the wheel, of the line and of the ready colors (return: dict)
                    get_choices_size: method used by get_places for know the place taken by the line and the ready colors (return: tuple ((number of ready colors on a row, height of all the rows)))
                    place_parts: method used for place the parts, and the circles on the chosen color (return: None)
                    place_handle: method used for place the two circles which show the choice: a border, and the color in it (return: None)

                widget methods:
                    get_change_value: method used by a widget for get the value to send to the program of the application (return: str)
                    receive_change: method used by a widget when the user changed the element in another program (return: bool (False if the value is refused))

                touch methods:
                    on_press: method called when the finger arrives: it chooses the color under it (return: None)
                    on_drag: method called at each movement: the color follows the finger, which stays on the part where it began (return: None)
                    on_release: method called when the finger leaves the palette (return: None)
                    is_touched: method used for know if the finger is on the palette (return: bool)
                    find_touched_part: method used for know which part of the palette is under the finger (return: str ("wheel", "line", name of a ready color, or "" if there is nothing))
                    touch_wheel: method used for choose the color of the wheel under the finger (return: None)
                    touch_line: method used for choose the brightness under the finger (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # the finger goes in all the directions on the wheel: it must not scroll the window
    keepsTouch = True

    # place of the color in the palette (a black color has no place on the wheel) and touch in progress, never saved
    _shade = None
    _touchedPart = ""

    def __init__(self, pickerColor: str = GRAPHIC_PICKER_COLOR, pickerHasBrightness: bool = True, pickerColors: list = None, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "ColorPicker", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ColorPicker", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicInput.__init__(self,
                                  inputText=inputText,
                                  elementName=elementName,
                                  elementArea=elementArea,
                                  elementColumns=elementColumns,
                                  elementRows=elementRows,
                                  elementIsVisible=elementIsVisible,
                                  elementIsEnabled=elementIsEnabled,
                                  id=id,
                                  readOnly=readOnly,
                                  classType=classType,
                                  description=description,
                                  extraData=extraData,
                                  classId=classId,
                                  classLevel=classLevel,
                                  classCode=classCode,
                                  className=className,
                                  isActive=isActive,
                                  instanceVersion=instanceVersion,
                                  classDescription=classDescription,
                                  tags=tags,
                                  sourceName=sourceName,
                                  timeToLive=timeToLive,
                                  priority=priority
                                  )

            # None: a list written in the parameters would be shared by all the instances
            if pickerColors is None:
                pickerColors = GRAPHIC_PICKER_COLORS

            if QtTool.check_color_conformity(pickerColor):
                if self.check_attribute_type_conformity(pickerHasBrightness, bool):
                    if ColorPicker.check_colors_conformity(pickerColors):
                        self._pickerColor = pickerColor
                        self._pickerHasBrightness = pickerHasBrightness
                        self._pickerColors = pickerColors.copy()
                    else:
                        raise TypeError("pickerColors must be a list of colors: #rrggbb")
                else:
                    raise TypeError("pickerHasBrightness must be bool")
            else:
                raise TypeError("pickerColor must be a color: #rrggbb")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def pickerColor(self):
        return self._pickerColor

    @pickerColor.setter
    def pickerColor(self, value):
        if self.readOnly == False:
            if QtTool.check_color_conformity(value):
                self._pickerColor = value
                self.update_update_informations()
            else:
                raise TypeError("pickerColor must be a color: #rrggbb")
        else:
            raise PermissionError("readOnly class")

    @property
    def pickerHasBrightness(self):
        return self._pickerHasBrightness

    @pickerHasBrightness.setter
    def pickerHasBrightness(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._pickerHasBrightness = value
                self.update_update_informations()
            else:
                raise TypeError("pickerHasBrightness must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def pickerColors(self):
        # copy: the list can not be modified from the outside
        return copy.copy(self._pickerColors)

    @pickerColors.setter
    def pickerColors(self, value):
        if self.readOnly == False:
            if ColorPicker.check_colors_conformity(value):
                self._pickerColors = value.copy()
                # one part by color: they are created again at the next drawing
                self._parts = None
                self.update_update_informations()
            else:
                raise TypeError("pickerColors must be a list of colors: #rrggbb")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_pickerColor_conformity(self):
        """
            method used for check the pickerColor attribute conformity

                return:
                    bool
        """
        pickerColorIsConform = False

        if QtTool.check_color_conformity(self.pickerColor):
            pickerColorIsConform = True

        return pickerColorIsConform

    def check_pickerHasBrightness_conformity(self):
        """
            method used for check the pickerHasBrightness attribute conformity

                return:
                    bool
        """
        pickerHasBrightnessIsConform = False

        if self.check_attribute_type_conformity(self.pickerHasBrightness, bool):
            pickerHasBrightnessIsConform = True

        return pickerHasBrightnessIsConform

    def check_pickerColors_conformity(self):
        """
            method used for check the pickerColors attribute conformity

                return:
                    bool
        """
        pickerColorsIsConform = False

        if ColorPicker.check_colors_conformity(self.pickerColors):
            pickerColorsIsConform = True

        return pickerColorsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicInput.check_attributes_conformity(self):
            if all([self.check_pickerColor_conformity(),
                    self.check_pickerHasBrightness_conformity(),
                    self.check_pickerColors_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """color methods"""
    @staticmethod
    def check_colors_conformity(colors: list):
        """
            method used for check if a value is a list of colors, not too long

                return:
                    bool
        """
        colorsAreConform = False

        if ColorPicker.check_attribute_type_conformity(colors, list) and len(colors) <= GRAPHIC_PICKER_MAX_COLORS:
            if all(QtTool.check_color_conformity(color) for color in colors):
                colorsAreConform = True

        return colorsAreConform

    @staticmethod
    def get_shade_from_color(color: str):
        """
            method used for get the place of a color in the palette
                - hue: place around the wheel (0: red, 1/3: green, 2/3: blue)
                - saturation: distance from the center of the wheel (0: white, 1: pure color)
                - brightness: place on the line (0: black)

                return:
                    tuple ((hue, saturation, brightness), each one from 0 to 1)
        """
        red, green, blue = [int(color[place:place + 2], 16) / 255 for place in (1, 3, 5)]

        return colorsys.rgb_to_hsv(red, green, blue)

    @staticmethod
    def get_color_from_shade(shade: tuple):
        """
            method used for get the color of a place of the palette

                return:
                    str (#rrggbb)
        """
        return "#" + "".join(f"{round(value * 255):02x}" for value in colorsys.hsv_to_rgb(*shade))

    @staticmethod
    def is_light_color(color: str):
        """
            method used for know if a color is light for the eyes: green looks lighter than red, and red lighter than blue

                return:
                    bool
        """
        red, green, blue = [int(color[place:place + 2], 16) / 255 for place in (1, 3, 5)]

        return 0.299 * red + 0.587 * green + 0.114 * blue > GRAPHIC_PICKER_LIGHT_LIMIT

    def get_shade(self):
        """
            method used for get the place of the chosen color in the palette
            (the last place of the finger is kept: all the places of the wheel give the same black, and the circle would jump)

                return:
                    tuple ((hue, saturation, brightness), each one from 0 to 1)
        """
        shade = self._shade

        if shade is None or ColorPicker.get_color_from_shade(shade) != self.pickerColor.lower():
            shade = ColorPicker.get_shade_from_color(self.pickerColor)

        return shade

    def choose_shade(self, shade: tuple):
        """
            method used for choose a color from its place in the palette, and give it to the program if it changed

                return:
                    None
        """
        if self.readOnly == False:
            self._shade = shade
            # the circle can move without change of color, example: on the wheel of a black color
            self.redraw()
            self.choose_color(ColorPicker.get_color_from_shade(shade))

    def choose_color(self, color: str):
        """
            method used for choose a color, and give it to the program if it changed

                return:
                    None
        """
        if self.readOnly == False and color.lower() != self.pickerColor.lower():
            self.pickerColor = color
            self.give_change(color)

    """parts methods"""
    def create_parts(self):
        """
            method used for create the wheel, the line, the ready colors and the circles which show the choice

                return:
                    None
        """
        self.add_part("wheel", "ColorWheelPart")
        self.add_part("line", "ColorLinePart")

        for number, color in enumerate(self.pickerColors):
            # the border is only visible on the chosen color
            self.add_part(f"border{number}", "CirclePart", partColor="quietText")
            self.add_part(f"color{number}", "CirclePart", partColor=color)

        for name in ["wheel", "line"]:
            self.add_part(f"{name}HandleBorder", "CirclePart")
            self.add_part(f"{name}Handle", "CirclePart")

    def get_places(self, width, height):
        """
            method used for calculate the places of the wheel, of the line and of the ready colors
            (high element: they are under the wheel, wide element: they are on its right)

                return:
                    dict ({"wheel": [left, top, width, height], "line": [...], "color0": [...]...}, without the line if it is not shown)
        """
        size = min(GraphicElement.scale(GRAPHIC_PICKER_LINE_SIZE), width, height)
        space = GraphicElement.scale(GRAPHIC_PICKER_SPACE)
        places = {}
        isWide = width > height
        hasChoices = self.pickerHasBrightness or self.pickerColors != []
        left = 0
        choicesWidth = width

        if isWide and hasChoices:
            # the wheel takes the height, never more than half of the element
            wheelSize = min(height, width / 2)
            left = wheelSize + space
            choicesWidth = max(size, width - left)

        # the wheel keeps at least half of a high element
        maximumHeight = height if isWide else height / 2
        columnsCount, choicesHeight = self.get_choices_size(choicesWidth, size, space)

        # too many colors for the place: they become smaller, until all of them are visible
        while choicesHeight > maximumHeight and size > 1:
            size *= 0.9
            space *= 0.9
            columnsCount, choicesHeight = self.get_choices_size(choicesWidth, size, space)

        if hasChoices == False:
            places["wheel"] = [0, 0, width, height]
            top = 0
        elif isWide:
            places["wheel"] = [0, 0, wheelSize, height]
            top = max(0, (height - choicesHeight) / 2)
        else:
            places["wheel"] = [0, 0, width, max(0, height - choicesHeight - space)]
            top = height - choicesHeight

        if self.pickerHasBrightness:
            places["line"] = [left, top, choicesWidth, size]
            top += size + space

        # the colors are spread on all the width
        step = choicesWidth / columnsCount

        for number in range(len(self.pickerColors)):
            row, column = divmod(number, columnsCount)
            places[f"color{number}"] = [left + column * step + (step - size) / 2, top + row * (size + space), size, size]

        return places

    def get_choices_size(self, width, size, space):
        """
            method used by get_places for know the place taken by the line and the ready colors
            (size: size of a color, space: space between two of them)

                return:
                    tuple ((number of ready colors on a row, height of all the rows))
        """
        columnsCount = max(1, int((width + space) // (size + space)))
        rowsCount = math.ceil(len(self.pickerColors) / columnsCount)

        if self.pickerHasBrightness:
            rowsCount += 1

        return columnsCount, max(0, rowsCount * (size + space) - space)

    def place_parts(self, width, height):
        """
            method used for place the parts, and the circles on the chosen color

                return:
                    None
        """
        places = self.get_places(width, height)
        ringSize = GraphicElement.scale(GRAPHIC_PICKER_RING_SIZE)
        hue, saturation, brightness = self.get_shade()

        for name, (left, top, partWidth, partHeight) in places.items():
            self.get_part(name).update({"elementArea": [left, top, partWidth, partHeight]})

        # the border is a bigger circle under the color, it stays in the place of the color
        for number, color in enumerate(self.pickerColors):
            left, top, size, size = places[f"color{number}"]
            isChosen = color.lower() == self.pickerColor.lower()
            margin = min(2 * ringSize, size / 2)
            self.get_part(f"border{number}").update({"elementArea": [left, top, size, size], "elementIsVisible": isChosen})
            self.get_part(f"color{number}").update({"elementArea": [left + margin / 2, top + margin / 2, size - margin, size - margin]})

        # place of the color on the wheel: the angles turn in the direction opposite to a clock
        left, top, wheelWidth, wheelHeight = places["wheel"]
        radius = min(wheelWidth, wheelHeight) / 2 * saturation
        angle = hue * 2 * math.pi
        center = (left + wheelWidth / 2 + math.cos(angle) * radius, top + wheelHeight / 2 - math.sin(angle) * radius)
        brightColor = ColorPicker.get_color_from_shade((hue, saturation, 1))
        handleSize = min(GraphicElement.scale(GRAPHIC_HANDLE_SIZE), width, height)
        self.place_handle("wheelHandle", center, handleSize, brightColor, [0, 0, width, height])

        for name in ["line", "lineHandleBorder", "lineHandle"]:
            self.get_part(name).update({"elementIsVisible": self.pickerHasBrightness})

        if self.pickerHasBrightness:
            left, top, lineWidth, lineHeight = places["line"]
            self.get_part("line").update({"partSecondColor": brightColor, "partRadius": lineHeight / 2})
            center = (left + lineHeight / 2 + (lineWidth - lineHeight) * brightness, top + lineHeight / 2)
            self.place_handle("lineHandle", center, lineHeight, self.pickerColor, [0, 0, width, height])

    def place_handle(self, name: str, center: tuple, size, color: str, limits: list):
        """
            method used for place the two circles which show the choice: a border, and the color in it
            (limits: area of the element, a circle is never cut by its border)

                return:
                    None
        """
        left = min(max(center[0] - size / 2, limits[0]), limits[0] + limits[2] - size)
        top = min(max(center[1] - size / 2, limits[1]), limits[1] + limits[3] - size)
        ringSize = min(GraphicElement.scale(GRAPHIC_PICKER_RING_SIZE), size / 2)
        borderColor = GRAPHIC_PICKER_BORDER_COLOR

        # a white border would not be seen around a light color
        if ColorPicker.is_light_color(color):
            borderColor = GRAPHIC_PICKER_DARK_BORDER_COLOR

        self.get_part(f"{name}Border").update({"elementArea": [left, top, size, size], "partColor": borderColor})
        self.get_part(name).update({"elementArea": [left + ringSize, top + ringSize, size - 2 * ringSize, size - 2 * ringSize], "partColor": color})

    """widget methods"""
    def get_change_value(self):
        """
            method used by a widget for get the value to send to the program of the application

                return:
                    str
        """
        return self.pickerColor

    def receive_change(self, value):
        """
            method used by a widget when the user changed the element in another program

                return:
                    bool (False if the value is refused)
        """
        success = False

        if self.readOnly == False and QtTool.check_color_conformity(value):
            self.pickerColor = value
            self.give_change(value)
            success = True

        return success

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives: it chooses the color under it

                return:
                    None
        """
        self._touchedPart = self.find_touched_part(point)

        if self._touchedPart.startswith("color"):
            self.choose_color(self.pickerColors[int(self._touchedPart[len("color"):])])
        else:
            self.on_drag(point)

    def on_drag(self, point: tuple):
        """
            method called at each movement: the color follows the finger, which stays on the part where it began

                return:
                    None
        """
        if self._touchedPart == "wheel":
            self.touch_wheel(point)
        elif self._touchedPart == "line":
            self.touch_line(point)

    def on_release(self, point: tuple):
        """
            method called when the finger leaves the palette

                return:
                    None
        """
        self._touchedPart = ""

    def is_touched(self):
        """
            method used for know if the finger is on the palette
            (example: the color given by a light bulb must wait, the circle must not leave the finger)

                return:
                    bool
        """
        # a palette hidden under the finger never receives the end of the touch
        return self._touchedPart != "" and QtTool.is_widget_visible(self.get_widget())

    def find_touched_part(self, point: tuple):
        """
            method used for know which part of the palette is under the finger

                return:
                    str ("wheel", "line", name of a ready color, or "" if there is nothing)
        """
        touchedPart = ""

        for name, (left, top, width, height) in self.get_places(*QtTool.get_widget_size(self.get_widget())).items():
            if left <= point[0] <= left + width and top <= point[1] <= top + height:
                touchedPart = name

        return touchedPart

    def touch_wheel(self, point: tuple):
        """
            method used for choose the color of the wheel under the finger
            (a finger out of the wheel chooses the nearest color, on its border)

                return:
                    None
        """
        left, top, width, height = self.get_places(*QtTool.get_widget_size(self.get_widget()))["wheel"]
        radius = min(width, height) / 2
        horizontalDistance = point[0] - left - width / 2
        verticalDistance = top + height / 2 - point[1]

        if radius > 0:
            hue = math.atan2(verticalDistance, horizontalDistance) / (2 * math.pi) % 1
            saturation = min(1, math.hypot(horizontalDistance, verticalDistance) / radius)
            brightness = self.get_shade()[2]

            # a black color would stay black everywhere on the wheel
            if brightness == 0 or self.pickerHasBrightness == False:
                brightness = 1

            self.choose_shade((hue, saturation, brightness))

    def touch_line(self, point: tuple):
        """
            method used for choose the brightness under the finger

                return:
                    None
        """
        left, top, width, height = self.get_places(*QtTool.get_widget_size(self.get_widget()))["line"]

        if width > height:
            brightness = min(1, max(0, (point[0] - left - height / 2) / (width - height)))
            hue, saturation, oldBrightness = self.get_shade()
            self.choose_shade((hue, saturation, brightness))

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in ["pickerColor", "pickerHasBrightness", "pickerColors"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicInput.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = GraphicInput.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'pickerColor': self.pickerColor,
                    'pickerHasBrightness': self.pickerHasBrightness,
                    'pickerColors': self.pickerColors
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.pickerColor = data['pickerColor']
                    self.pickerHasBrightness = data['pickerHasBrightness']
                    self.pickerColors = data['pickerColors']

                    if GraphicInput.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{GraphicInput.__str__(self)}\
                pickerColor: {self.pickerColor}\n\
                pickerHasBrightness: {self.pickerHasBrightness}\n\
                pickerColors: {self.pickerColors}\n")
        else:
            return NOT_CONFORM_TEXT
