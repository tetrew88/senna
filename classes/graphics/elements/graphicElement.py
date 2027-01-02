"""extra import"""
import copy
import os

"""core imports"""
from globalValues import GRAPHIC_DISABLED_OPACITY
from globalValues import GRAPHIC_ICONS_FOLDER_NAME
from globalValues import GRAPHIC_MAXIMUM_SCALE
from globalValues import GRAPHIC_VECTOR_EXTENSION
from globalValues import GRAPHIC_MAX_COLUMNS
from globalValues import GRAPHIC_MINIMUM_SCALE
from globalValues import GRAPHIC_WINDOW_HEIGHT
from globalValues import GRAPHIC_WINDOW_WIDTH
from globalValues import TOUCH_DRAG
from globalValues import TOUCH_LONG_PRESS
from globalValues import TOUCH_PRESS
from globalValues import TOUCH_RELEASE
from globalValues import TOUCH_SWIPES
from globalValues import TOUCH_TAP
from classes.graphics.graphicTheme import GraphicTheme
from classes.registries.classRegistry import ClassRegistry
from classes.tools.qtTools.qtTool import QtTool
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic element"
BASIC_CLASS_DESCRIPTION = "class mother of all the graphic elements of senna"

class GraphicElement(MainClass):
    """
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

            heritage:
                MainClass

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

                graphic element informations:
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)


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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: GraphicElement)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: GraphicElement)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: GraphicElement)
                    check_element_area_conformity: method used for check if a value is the place of an element: [left, top, width, height] (return: bool)
                    check_cells_conformity: method used for check if a value is a number of columns or rows (return: bool)
                    check_color_name_conformity: method used for check if a value is a color: the name of a color of the theme ("accent"), or directly a color ("#ff8a3d") (return: bool)
                    get_gestures: method used for get the names of all the gestures (return: list of str)
                    set_graphic_theme: method used for choose the theme of all the elements of the program, before their creation (return: bool (False if the value is not a theme))
                    get_graphic_theme: method used for get the theme of the program: if nothing was chosen, it is created with the registry (a mod can replace it) (return: GraphicTheme)
                    set_display_scale: method used for calculate the size of the letters, margins... from the size of the window: bigger on a big screen, smaller on a small one (return: bool (True if the scale is different))
                    scale: method used for adapt a size to the size of the window (return: float (in pixels))
                    get_theme_size: method used for get a size of the theme, adapted to the size of the window (return: float (in pixels))
                    get_icon_path: method used for get the picture of an icon of senna from its name, to give to an element which accepts a picture (return: str ("" if the icon does not exist))
                    set_class_registry: method used for give to the elements the registry of the program, which contains the classes of the mods (return: bool (False if the value is not a registry))
                    get_class_registry: method used for get the registry of the program, a new one is created if nothing was given (return: ClassRegistry)
                    get_element_class: method used for get the class of an element from its name, replaced or not by a mod (return: class (KeyError if it is not the name of a graphic element: it is an error of the program))

                check methods:
                    check_elementName_conformity: method used for check the elementName attribute conformity (return: bool)
                    check_elementArea_conformity: method used for check the elementArea attribute conformity (return: bool)
                    check_elementColumns_conformity: method used for check the elementColumns attribute conformity (return: bool)
                    check_elementRows_conformity: method used for check the elementRows attribute conformity (return: bool)
                    check_elementIsVisible_conformity: method used for check the elementIsVisible attribute conformity (return: bool)
                    check_elementIsEnabled_conformity: method used for check the elementIsEnabled attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the parts of the element with add_part, written again by the daughters (return: None)
                    place_parts: method used for place the parts and give them their values before each drawing, written again by the daughters (return: None)
                    add_part: method used for create a part from the name of its class: the parts are drawn in the order of their creation (return: GraphicPart)
                    get_parts: method used for get the parts of the element, they are created at the first call (return: dict ({name: GraphicPart}))
                    get_part: method used for get a part of the element (example: "text") (return: GraphicPart (None if the name is unknown))

                draw methods:
                    draw: method called by Qt when the element must be drawn (return: None)
                    draw_parts: method used for draw all the visible parts of the element (return: None)
                    redraw: method used for ask a new drawing, called at each modification of the element: any thread can use it (return: bool (False if the element has no widget))
                    update_update_informations: method called at each modification of the class: the element is drawn again with its new values (return: None)

                widget methods:
                    create_widget: method used for show the element in a widget of Qt, in the main thread of the program (return: QtDrawnWidget (None if the widget can not be created))
                    build_widget: method used by create_widget for create the widget of Qt, at the place of the element (return: QtDrawnWidget (None if the widget can not be created))
                    get_widget: method used for get the widget created by create_widget (return: QtDrawnWidget (None if the element is not shown))
                    remove_widget: method used for remove the element from the window, create_widget can show it again (return: bool (False if the element has no widget))
                    update_widget: method used for give to the widget the new values of the element: any thread can use it (return: None)
                    place: method used for place the element in its container, its widget moves too (return: bool (False if the class is locked or if the area is not conform))
                    get_rows_count: method used by a container for know how many rows the element needs, written again by an element whose height depends on its width (return: int)
                    move_widget: method used by a container with columns for move the widget: elementArea does not change, the description of the element stays the same on all the screens (return: bool (False if the element has no widget))

                touch methods:
                    set_gesture_method: method used for choose the method called when the user does a gesture on the element, it receives the element (return: bool (False if the gesture is unknown or if the value is not a method))
                    receive_gesture: method called by QtTool at each gesture: the element reacts, then the method of the program is called (return: bool (False if the element can not be touched))
                    on_press: method called when the finger arrives on the element (return: None)
                    on_drag: method called at each movement of the finger (return: None)
                    on_release: method called when the finger leaves the element (return: None)
                    on_tap: method called after a short touch (return: None)
                    on_long_press: method called during a long touch (return: None)
                    on_swipe: method called after a quick movement (gesture: "swipeLeft", "swipeRight", "swipeUp" or "swipeDown") (return: None)
                    on_resize: method called when the size of the widget changes (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # theme and registry shared by all the elements of the program (None: created at the first use)
    graphicTheme = None
    classRegistry = None

    # size of the letters, margins... compared to their basic size, calculated by the window from its size
    displayScale = 1.0

    # values chosen by the daughters: the user can touch the element, the finger on it never scrolls the window, its drawing is kept in memory
    isTouchable = False
    keepsTouch = False
    keepsPicture = False

    # values which only exist in the current program, never saved
    _parts = None
    _widget = None
    _picture = None
    _pictureSize = (0, 0)
    _lastDrawingSize = None
    _gestureMethods = None

    def __init__(self, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "GraphicElement", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicElement", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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
            if elementArea is None:
                elementArea = [0, 0, 0, 0]

            if self.check_attribute_type_conformity(elementName, str):
                if GraphicElement.check_element_area_conformity(elementArea):
                    if GraphicElement.check_cells_conformity(elementColumns):
                        if GraphicElement.check_cells_conformity(elementRows):
                            if self.check_attribute_type_conformity(elementIsVisible, bool):
                                if self.check_attribute_type_conformity(elementIsEnabled, bool):
                                    self._elementName = elementName
                                    self._elementArea = elementArea.copy()
                                    self._elementColumns = elementColumns
                                    self._elementRows = elementRows
                                    self._elementIsVisible = elementIsVisible
                                    self._elementIsEnabled = elementIsEnabled
                                else:
                                    raise TypeError("elementIsEnabled must be bool")
                            else:
                                raise TypeError("elementIsVisible must be bool")
                        else:
                            raise TypeError("elementRows must be a positive int")
                    else:
                        raise TypeError("elementColumns must be a positive int")
                else:
                    raise TypeError("elementArea must be a list: [left, top, width, height]")
            else:
                raise TypeError("elementName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_element_area_conformity(area: list):
        """
            method used for check if a value is the place of an element: [left, top, width, height]

                return:
                    bool
        """
        return GraphicElement.check_attribute_type_conformity(area, list) and QtTool.check_area_conformity(area)

    @staticmethod
    def check_cells_conformity(count: int):
        """
            method used for check if a value is a number of columns or rows

                return:
                    bool
        """
        countIsConform = False

        if GraphicElement.check_attribute_type_conformity(count, int) and GraphicElement.check_attribute_type_conformity(count, bool) == False:
            countIsConform = 0 < count <= GRAPHIC_MAX_COLUMNS

        return countIsConform

    @staticmethod
    def check_color_name_conformity(color: str):
        """
            method used for check if a value is a color: the name of a color of the theme ("accent"), or directly a color ("#ff8a3d")
            (a name unknown by the theme is accepted: the theme of another program can know it)

                return:
                    bool
        """
        colorIsConform = False

        if GraphicElement.check_attribute_type_conformity(color, str):
            colorIsConform = color.startswith("#") == False or QtTool.check_color_conformity(color)

        return colorIsConform

    @staticmethod
    def get_gestures():
        """
            method used for get the names of all the gestures

                return:
                    list of str
        """
        return [TOUCH_PRESS, TOUCH_DRAG, TOUCH_RELEASE, TOUCH_TAP, TOUCH_LONG_PRESS] + list(TOUCH_SWIPES.values())

    @staticmethod
    def set_graphic_theme(theme: GraphicTheme):
        """
            method used for choose the theme of all the elements of the program, before their creation
            (an element already shown takes it at its next drawing, see redraw)

                return:
                    bool (False if the value is not a theme)
        """
        success = False

        if GraphicElement.check_attribute_type_conformity(theme, GraphicTheme):
            GraphicElement.graphicTheme = theme
            success = True

        return success

    @staticmethod
    def get_graphic_theme():
        """
            method used for get the theme of the program: if nothing was chosen, it is created with the registry (a mod can replace it)

                return:
                    GraphicTheme
        """
        if GraphicElement.graphicTheme is None:
            GraphicElement.graphicTheme = GraphicElement.get_class_registry().get_class("GraphicTheme")(readOnly=False)

        return GraphicElement.graphicTheme

    @staticmethod
    def set_display_scale(width, height):
        """
            method used for calculate the size of the letters, margins... from the size of the window: bigger on a big screen, smaller on a small one
            (it stays between two limits: the texts can always be read, see GRAPHIC_MINIMUM_SCALE and GRAPHIC_MAXIMUM_SCALE)

                return:
                    bool (True if the scale is different)
        """
        scale = min(width / GRAPHIC_WINDOW_WIDTH, height / GRAPHIC_WINDOW_HEIGHT)
        scale = min(GRAPHIC_MAXIMUM_SCALE, max(GRAPHIC_MINIMUM_SCALE, scale))
        isDifferent = scale != GraphicElement.displayScale
        GraphicElement.displayScale = scale

        return isDifferent

    @staticmethod
    def scale(size):
        """
            method used for adapt a size to the size of the window

                return:
                    float (in pixels)
        """
        return size * GraphicElement.displayScale

    @staticmethod
    def get_theme_size(name: str):
        """
            method used for get a size of the theme, adapted to the size of the window

                return:
                    float (in pixels)
        """
        return GraphicElement.scale(GraphicElement.get_graphic_theme().get_size(name))

    @staticmethod
    def get_icon_path(iconName: str):
        """
            method used for get the picture of an icon of senna from its name, to give to an element which accepts a picture (example: IconButton)

                example:
                    IconButton(buttonPicturePath=GraphicElement.get_icon_path("house"))

                return:
                    str ("" if the icon does not exist)
        """
        iconPath = ""

        # only a name: a path would read a file outside of the folder of the icons
        if GraphicElement.check_attribute_type_conformity(iconName, str) and iconName.replace("-", "").isalnum():
            path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), GRAPHIC_ICONS_FOLDER_NAME, iconName + GRAPHIC_VECTOR_EXTENSION)

            if os.path.isfile(path):
                iconPath = path

        return iconPath

    @staticmethod
    def set_class_registry(classRegistry: ClassRegistry):
        """
            method used for give to the elements the registry of the program, which contains the classes of the mods

                return:
                    bool (False if the value is not a registry)
        """
        success = False

        if GraphicElement.check_attribute_type_conformity(classRegistry, ClassRegistry):
            GraphicElement.classRegistry = classRegistry
            success = True

        return success

    @staticmethod
    def get_class_registry():
        """
            method used for get the registry of the program, a new one is created if nothing was given

                return:
                    ClassRegistry
        """
        if GraphicElement.classRegistry is None:
            GraphicElement.classRegistry = ClassRegistry(readOnly=False)

        return GraphicElement.classRegistry

    @staticmethod
    def get_element_class(className: str):
        """
            method used for get the class of an element from its name, replaced or not by a mod

                return:
                    class (KeyError if it is not the name of a graphic element: it is an error of the program)
        """
        elementClass = GraphicElement.get_class_registry().get_class(className)

        if elementClass is None or issubclass(elementClass, GraphicElement) == False:
            raise KeyError(f"unknown graphic element: {className}")

        return elementClass

    ###Properties###
    @property
    def elementName(self):
        return self._elementName

    @elementName.setter
    def elementName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._elementName = value
                self.update_update_informations()
            else:
                raise TypeError("elementName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def elementArea(self):
        # copy: the list can not be modified from the outside
        return copy.copy(self._elementArea)

    @elementArea.setter
    def elementArea(self, value):
        if self.readOnly == False:
            if GraphicElement.check_element_area_conformity(value):
                self._elementArea = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("elementArea must be a list: [left, top, width, height]")
        else:
            raise PermissionError("readOnly class")

    @property
    def elementColumns(self):
        return self._elementColumns

    @elementColumns.setter
    def elementColumns(self, value):
        if self.readOnly == False:
            if GraphicElement.check_cells_conformity(value):
                self._elementColumns = value
                self.update_update_informations()
            else:
                raise TypeError("elementColumns must be a positive int")
        else:
            raise PermissionError("readOnly class")

    @property
    def elementRows(self):
        return self._elementRows

    @elementRows.setter
    def elementRows(self, value):
        if self.readOnly == False:
            if GraphicElement.check_cells_conformity(value):
                self._elementRows = value
                self.update_update_informations()
            else:
                raise TypeError("elementRows must be a positive int")
        else:
            raise PermissionError("readOnly class")

    @property
    def elementIsVisible(self):
        return self._elementIsVisible

    @elementIsVisible.setter
    def elementIsVisible(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._elementIsVisible = value
                self.update_update_informations()
            else:
                raise TypeError("elementIsVisible must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def elementIsEnabled(self):
        return self._elementIsEnabled

    @elementIsEnabled.setter
    def elementIsEnabled(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._elementIsEnabled = value
                self.update_update_informations()
            else:
                raise TypeError("elementIsEnabled must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_elementName_conformity(self):
        """
            method used for check the elementName attribute conformity

                return:
                    bool
        """
        elementNameIsConform = False

        if self.check_attribute_type_conformity(self.elementName, str):
            elementNameIsConform = True

        return elementNameIsConform

    def check_elementArea_conformity(self):
        """
            method used for check the elementArea attribute conformity

                return:
                    bool
        """
        elementAreaIsConform = False

        if GraphicElement.check_element_area_conformity(self.elementArea):
            elementAreaIsConform = True

        return elementAreaIsConform

    def check_elementColumns_conformity(self):
        """
            method used for check the elementColumns attribute conformity

                return:
                    bool
        """
        elementColumnsIsConform = False

        if GraphicElement.check_cells_conformity(self.elementColumns):
            elementColumnsIsConform = True

        return elementColumnsIsConform

    def check_elementRows_conformity(self):
        """
            method used for check the elementRows attribute conformity

                return:
                    bool
        """
        elementRowsIsConform = False

        if GraphicElement.check_cells_conformity(self.elementRows):
            elementRowsIsConform = True

        return elementRowsIsConform

    def check_elementIsVisible_conformity(self):
        """
            method used for check the elementIsVisible attribute conformity

                return:
                    bool
        """
        elementIsVisibleIsConform = False

        if self.check_attribute_type_conformity(self.elementIsVisible, bool):
            elementIsVisibleIsConform = True

        return elementIsVisibleIsConform

    def check_elementIsEnabled_conformity(self):
        """
            method used for check the elementIsEnabled attribute conformity

                return:
                    bool
        """
        elementIsEnabledIsConform = False

        if self.check_attribute_type_conformity(self.elementIsEnabled, bool):
            elementIsEnabledIsConform = True

        return elementIsEnabledIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_elementName_conformity(),
                    self.check_elementArea_conformity(),
                    self.check_elementColumns_conformity(),
                    self.check_elementRows_conformity(),
                    self.check_elementIsVisible_conformity(),
                    self.check_elementIsEnabled_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the parts of the element with add_part, written again by the daughters

                return:
                    None
        """
        pass

    def place_parts(self, width, height):
        """
            method used for place the parts and give them their values before each drawing, written again by the daughters

                return:
                    None
        """
        pass

    def add_part(self, name: str, className: str, **values):
        """
            method used for create a part from the name of its class: the parts are drawn in the order of their creation

                return:
                    GraphicPart
        """
        partClass = GraphicElement.get_element_class(className)
        part = partClass(elementName=name, readOnly=False, **values)
        self._parts[name] = part

        return part

    def get_parts(self):
        """
            method used for get the parts of the element, they are created at the first call

                return:
                    dict ({name: GraphicPart})
        """
        if self._parts is None:
            self._parts = {}
            self.create_parts()

        return self._parts

    def get_part(self, name: str):
        """
            method used for get a part of the element (example: "text")

                return:
                    GraphicPart (None if the name is unknown)
        """
        return self.get_parts().get(name)

    """draw methods"""
    def draw(self, painter, width, height):
        """
            method called by Qt when the element must be drawn
            (a disabled element, or an element which keeps its picture, is first drawn in memory)
            (an element drawn two times without any change is also kept in memory: a page which slides stays smooth on a small computer)

                return:
                    None
        """
        isUnchanged = self._widget is not None and self._lastDrawingSize == (width, height)
        self._lastDrawingSize = (width, height)

        if self.elementIsEnabled == False or self.keepsPicture or isUnchanged:
            if self._picture is None or self._pictureSize != (width, height):
                self._picture = QtTool.create_picture(width, height, self.draw_parts, QtTool.get_pixel_ratio(painter))
                self._pictureSize = (width, height)

            opacity = 100

            if self.elementIsEnabled == False:
                opacity = GRAPHIC_DISABLED_OPACITY

            QtTool.draw_picture(painter, (0, 0, width, height), self._picture, opacity)
        else:
            self.draw_parts(painter, width, height)

    def draw_parts(self, painter, width, height):
        """
            method used for draw all the visible parts of the element

                return:
                    None
        """
        parts = self.get_parts()
        self.place_parts(width, height)

        for part in parts.values():
            if part.elementIsVisible:
                part.draw_part(painter)

    def redraw(self):
        """
            method used for ask a new drawing, called at each modification of the element: any thread can use it

                return:
                    bool (False if the element has no widget)
        """
        self._picture = None
        self._lastDrawingSize = None
        success = False

        if self._widget is not None:
            if QtTool.is_window_thread():
                success = QtTool.redraw_widget(self._widget)
            else:
                success = QtTool.call_in_window(QtTool.redraw_widget, self._widget)

        return success

    def update_update_informations(self):
        """
            method called at each modification of the class: the element is drawn again with its new values

                return:
                    None
        """
        MainClass.update_update_informations(self)
        self.update_widget()

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for show the element in a widget of Qt, in the main thread of the program
            (parentWidget: widget of the window or of the container)

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        # an element is never shown two times: its old widget is removed
        self.remove_widget()
        widget = self.build_widget(parentWidget)

        if widget is not None:
            self._widget = widget

            if self.isTouchable:
                QtTool.listen_touch(widget, self.receive_gesture)

                if self.keepsTouch:
                    QtTool.keep_touch(widget)

            self.update_widget()

        return widget

    def build_widget(self, parentWidget=None):
        """
            method used by create_widget for create the widget of Qt, at the place of the element

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        widget = QtTool.create_widget(parentWidget, drawMethod=self.draw, resizeMethod=self.on_resize)
        QtTool.place_widget(widget, self.elementArea)

        return widget

    def get_widget(self):
        """
            method used for get the widget created by create_widget

                return:
                    QtDrawnWidget (None if the element is not shown)
        """
        return self._widget

    def remove_widget(self):
        """
            method used for remove the element from the window, create_widget can show it again

                return:
                    bool (False if the element has no widget)
        """
        success = False

        if self._widget is not None:
            QtTool.stop_listen_touch(self._widget)
            success = QtTool.delete_widget(self._widget)
            self._widget = None
            self._picture = None
            self._lastDrawingSize = None

        return success

    def update_widget(self):
        """
            method used for give to the widget the new values of the element: any thread can use it

                return:
                    None
        """
        if self._widget is not None:
            if QtTool.is_window_thread():
                if self.elementIsVisible:
                    QtTool.show_widget(self._widget)
                else:
                    QtTool.hide_widget(self._widget)

                self.redraw()
            else:
                QtTool.call_in_window(self.update_widget)

    def place(self, area: list):
        """
            method used for place the element in its container, its widget moves too

                return:
                    bool (False if the class is locked or if the area is not conform)
        """
        success = False

        if self.readOnly == False and GraphicElement.check_element_area_conformity(area):
            self.elementArea = list(area)
            success = True

            if self._widget is not None:
                success = QtTool.place_widget(self._widget, area)

        return success

    def get_rows_count(self, width, rowHeight):
        """
            method used by a container for know how many rows the element needs, written again by an element whose height depends on its width
            (width, rowHeight: in pixels, rowHeight is 0 if the rows have no minimum height)

                return:
                    int
        """
        return self.elementRows

    def move_widget(self, area: tuple):
        """
            method used by a container with columns for move the widget: elementArea does not change, the description of the element stays the same on all the screens

                return:
                    bool (False if the element has no widget)
        """
        return QtTool.place_widget(self._widget, area)

    """touch methods"""
    def set_gesture_method(self, gesture: str, method):
        """
            method used for choose the method called when the user does a gesture on the element, it receives the element
            (gesture: see the touch values of globalValues; None in place of the method: nothing is called)

                return:
                    bool (False if the gesture is unknown or if the value is not a method)
        """
        success = False

        if gesture in GraphicElement.get_gestures() and (method is None or callable(method)):
            if self._gestureMethods is None:
                self._gestureMethods = {}

            self._gestureMethods[gesture] = method
            success = True

        return success

    def receive_gesture(self, gesture: str, point: tuple):
        """
            method called by QtTool at each gesture: the element reacts, then the method of the program is called

                return:
                    bool (False if the element can not be touched)
        """
        success = False

        if self.elementIsVisible and self.elementIsEnabled:
            if gesture == TOUCH_PRESS:
                self.on_press(point)
            elif gesture == TOUCH_DRAG:
                self.on_drag(point)
            elif gesture == TOUCH_RELEASE:
                self.on_release(point)
            elif gesture == TOUCH_TAP:
                self.on_tap(point)
            elif gesture == TOUCH_LONG_PRESS:
                self.on_long_press(point)
            else:
                self.on_swipe(gesture)

            if self._gestureMethods is not None and self._gestureMethods.get(gesture) is not None:
                QtTool.execute_method(self._gestureMethods[gesture], self)

            success = True

        return success

    """methods written again by the daughters"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives on the element

                return:
                    None
        """
        pass

    def on_drag(self, point: tuple):
        """
            method called at each movement of the finger

                return:
                    None
        """
        pass

    def on_release(self, point: tuple):
        """
            method called when the finger leaves the element

                return:
                    None
        """
        pass

    def on_tap(self, point: tuple):
        """
            method called after a short touch

                return:
                    None
        """
        pass

    def on_long_press(self, point: tuple):
        """
            method called during a long touch

                return:
                    None
        """
        pass

    def on_swipe(self, gesture: str):
        """
            method called after a quick movement (gesture: "swipeLeft", "swipeRight", "swipeUp" or "swipeDown")

                return:
                    None
        """
        pass

    def on_resize(self, width, height):
        """
            method called when the size of the widget changes

                return:
                    None
        """
        pass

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
                for key in ["elementName", "elementArea", "elementColumns", "elementRows", "elementIsVisible", "elementIsEnabled"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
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
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'elementName': self.elementName,
                    'elementArea': self.elementArea,
                    'elementColumns': self.elementColumns,
                    'elementRows': self.elementRows,
                    'elementIsVisible': self.elementIsVisible,
                    'elementIsEnabled': self.elementIsEnabled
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
                    self.elementName = data['elementName']
                    self.elementArea = data['elementArea']
                    self.elementColumns = data['elementColumns']
                    self.elementRows = data['elementRows']
                    self.elementIsVisible = data['elementIsVisible']
                    self.elementIsEnabled = data['elementIsEnabled']

                    if MainClass.from_dict(self, data):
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
            return (f"{MainClass.__str__(self)}\
                elementName: {self.elementName}\n\
                elementArea: {self.elementArea}\n\
                elementColumns: {self.elementColumns}\n\
                elementRows: {self.elementRows}\n\
                elementIsVisible: {self.elementIsVisible}\n\
                elementIsEnabled: {self.elementIsEnabled}\n")
        else:
            return NOT_CONFORM_TEXT
