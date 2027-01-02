"""extra import"""
import math

"""core imports"""
from globalValues import GRAPHIC_COLUMN_WIDTH
from globalValues import GRAPHIC_ROW_HEIGHT
from globalValues import GRAPHIC_WINDOW_HEIGHT
from globalValues import GRAPHIC_WINDOW_WIDTH
from globalValues import WEB_MAXIMUM_PAGE_HEIGHT
from globalValues import KEYBOARD_FIELD_MARGIN
from classes.graphics.elements.containers.graphicContainer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic window"
BASIC_CLASS_DESCRIPTION = "window of a program"

class GraphicWindow(GraphicContainer):
    """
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

            heritage:
                MainClass
                GraphicElement
                GraphicContainer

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
                containerColumns: int
                containerSpacing: int
                containerColumnWidth: int
                containerRowHeight: int
                containerMaximumRowHeight: int
                windowTitle: str
                windowWidth: int
                windowHeight: int
                windowIsFullScreen: bool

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

                graphic window informations:
                    windowTitle: title of the window (str)
                    windowWidth: width at the opening, in pixels (never more than the screen) (int)
                    windowHeight: height at the opening, in pixels (never more than the screen) (int)
                    windowIsFullScreen: allow to use all the screen (example: tablet on a wall) (bool)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: GraphicWindow)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: GraphicWindow)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: GraphicWindow)

                check methods:
                    check_windowTitle_conformity: method used for check the windowTitle attribute conformity (return: bool)
                    check_windowWidth_conformity: method used for check the windowWidth attribute conformity (return: bool)
                    check_windowHeight_conformity: method used for check the windowHeight attribute conformity (return: bool)
                    check_windowIsFullScreen_conformity: method used for check the windowIsFullScreen attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                window methods:
                    open: method used for create the window with all its elements, then show it (return: bool (False if Qt is not installed, or if there is no screen))
                    close: method used for close the window, open can show it again (return: bool (False if the window is not opened))
                    set_close_method: method used for choose the method called when the window is closed, it receives nothing (return: bool (False if the value is not a method))
                    on_close: method called when the user or the program closes the window (return: None)

                visitor methods:
                    set_visitor_size: method used for show the window in the browser of a visitor (see WebWindow), instead of a screen (return: bool (False if a size is not conform))
                    get_visible_height: method used for get the height of the screen: the one of the window, except in the browser of a visitor (return: float (in pixels))
                    get_visitor_layout: method used for know what the browser of a visitor must do when it scrolls the window (return: dict)
                    get_visitor_page: method used by get_visitor_layout for get the name of what is shown: a cover hides the page, and the browser must go back to the top for show it (return: str)

                cover methods:
                    show_cover: method used for show an element above all the window (example: LockScreen): the elements under it can not be touched, and the keyboard can not write in them (return: bool (False if the value is not a graphic element, or if the window is not created))
                    hide_cover: method used for remove the cover: the window can be used again (return: bool (False if there is no cover))
                    get_cover: method used for get the element shown above all the window (return: GraphicElement (None if there is no cover))
                    get_covered_widgets: method used for get the widgets which can not be used under a cover, a daughter adds its own ones (return: list of QtDrawnWidget)
                    place_cover: method used for give all the window to the cover, called when the size changes (return: None)

                keyboard methods:
                    show_keyboard: method used for show a keyboard at the bottom of the window (see VirtualKeyboard), the content goes up if the field is under it (return: bool (False if a value is not conform, or if the window is not created))
                    hide_keyboard: method used for remove the keyboard: the content takes back its place (return: bool (False if there is no keyboard))
                    get_keyboard: method used for get the keyboard shown at the bottom of the window (return: VirtualKeyboard (None if there is no keyboard))
                    place_keyboard: method used by on_resize for place the keyboard above all the elements, and move the content: the field is always visible (return: None)
                    set_arrow_method: method used for receive the arrows of the real keyboard: ARROW_LEFT, ARROW_RIGHT, ARROW_UP or ARROW_DOWN (return: bool (False if the class is locked or if the value is not a method, None for remove it))
                    receive_arrow: method called when an arrow of the keyboard is pressed (return: None)

                parts methods:
                    create_parts: method used for create the background of the window (return: None)
                    place_parts: method used for place the background on all the window (return: None)

                place methods:
                    on_resize: method called when the size of the window changes (example: a tablet is turned): the letters, the columns and the places are adapted (return: None)
                    get_content_widget: method used for get the widget which contains the elements: it can be higher than the window (return: QtDrawnWidget (None if the window is not created))
                    set_content_height: method used by place_elements for give the height needed by the elements: the finger or the wheel of the mouse scrolls the content (return: None)
                    get_content_size: method used for get the size where the elements are placed: only the visible part (return: tuple (width, height))
                    get_content_area: method used for keep a margin around the elements (return: tuple)

                widget methods:
                    build_widget: method used by create_widget for create the window of Qt (return: QtDrawnWidget (None if the window can not be created))
                    remove_widget: method used for remove the window and its elements (return: bool (False if the window is not created))
                    update_widget: method used for draw the window again, only open and close show or hide it (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # method of the program, never saved
    _closeMethod = None

    # element shown above all the window, see show_cover, never saved
    _cover = None

    # keyboard shown at the bottom of the window, see show_keyboard, never saved
    _keyboard = None

    # height of the screen of a visitor, see set_visitor_size (0: the window is on a real screen), never saved
    _visibleHeight = 0

    # in the browser of a visitor: the window becomes as high as its content and the browser scrolls it (True), or it stays exactly as on a screen (False)
    isScrolledByBrowser = True

    # the window is shown in a browser, see set_visitor_size, never saved
    _isInBrowser = False

    # method which receives the arrows of the keyboard, see set_arrow_method, never saved
    _arrowMethod = None
    _arrowListener = None

    # scroll area of Qt which contains the elements, never saved
    _scrollArea = None

    def __init__(self, windowTitle: str = "", windowWidth: int = GRAPHIC_WINDOW_WIDTH, windowHeight: int = GRAPHIC_WINDOW_HEIGHT, windowIsFullScreen: bool = False, containerColumns: int = 3, containerSpacing: int = 12, containerColumnWidth: int = GRAPHIC_COLUMN_WIDTH, containerRowHeight: int = GRAPHIC_ROW_HEIGHT, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "GraphicWindow", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicWindow", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicContainer.__init__(self,
                                      containerColumns=containerColumns,
                                      containerSpacing=containerSpacing,
                                      containerColumnWidth=containerColumnWidth,
                                      containerRowHeight=containerRowHeight,
                                      containerMaximumRowHeight=containerMaximumRowHeight,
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

            if self.check_attribute_type_conformity(windowTitle, str):
                if QtTool.check_size_conformity(windowWidth):
                    if QtTool.check_size_conformity(windowHeight):
                        if self.check_attribute_type_conformity(windowIsFullScreen, bool):
                            self._windowTitle = windowTitle
                            self._windowWidth = windowWidth
                            self._windowHeight = windowHeight
                            self._windowIsFullScreen = windowIsFullScreen
                        else:
                            raise TypeError("windowIsFullScreen must be bool")
                    else:
                        raise TypeError("windowHeight must be a positive number")
                else:
                    raise TypeError("windowWidth must be a positive number")
            else:
                raise TypeError("windowTitle must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def windowTitle(self):
        return self._windowTitle

    @windowTitle.setter
    def windowTitle(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._windowTitle = value
                self.update_update_informations()
            else:
                raise TypeError("windowTitle must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def windowWidth(self):
        return self._windowWidth

    @windowWidth.setter
    def windowWidth(self, value):
        if self.readOnly == False:
            if QtTool.check_size_conformity(value):
                self._windowWidth = value
                self.update_update_informations()
            else:
                raise TypeError("windowWidth must be a positive number")
        else:
            raise PermissionError("readOnly class")

    @property
    def windowHeight(self):
        return self._windowHeight

    @windowHeight.setter
    def windowHeight(self, value):
        if self.readOnly == False:
            if QtTool.check_size_conformity(value):
                self._windowHeight = value
                self.update_update_informations()
            else:
                raise TypeError("windowHeight must be a positive number")
        else:
            raise PermissionError("readOnly class")

    @property
    def windowIsFullScreen(self):
        return self._windowIsFullScreen

    @windowIsFullScreen.setter
    def windowIsFullScreen(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._windowIsFullScreen = value
                self.update_update_informations()
            else:
                raise TypeError("windowIsFullScreen must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_windowTitle_conformity(self):
        """
            method used for check the windowTitle attribute conformity

                return:
                    bool
        """
        windowTitleIsConform = False

        if self.check_attribute_type_conformity(self.windowTitle, str):
            windowTitleIsConform = True

        return windowTitleIsConform

    def check_windowWidth_conformity(self):
        """
            method used for check the windowWidth attribute conformity

                return:
                    bool
        """
        windowWidthIsConform = False

        if QtTool.check_size_conformity(self.windowWidth):
            windowWidthIsConform = True

        return windowWidthIsConform

    def check_windowHeight_conformity(self):
        """
            method used for check the windowHeight attribute conformity

                return:
                    bool
        """
        windowHeightIsConform = False

        if QtTool.check_size_conformity(self.windowHeight):
            windowHeightIsConform = True

        return windowHeightIsConform

    def check_windowIsFullScreen_conformity(self):
        """
            method used for check the windowIsFullScreen attribute conformity

                return:
                    bool
        """
        windowIsFullScreenIsConform = False

        if self.check_attribute_type_conformity(self.windowIsFullScreen, bool):
            windowIsFullScreenIsConform = True

        return windowIsFullScreenIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicContainer.check_attributes_conformity(self):
            if all([self.check_windowTitle_conformity(),
                    self.check_windowWidth_conformity(),
                    self.check_windowHeight_conformity(),
                    self.check_windowIsFullScreen_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """window methods"""
    def open(self):
        """
            method used for create the window with all its elements, then show it

                return:
                    bool (False if Qt is not installed, or if there is no screen)
        """
        success = False

        if QtTool.create_application(self.windowTitle) and self.create_widget() is not None:
            success = QtTool.show_widget(self._widget, self.windowIsFullScreen and self._isInBrowser == False)

            if self._arrowListener is None:
                self._arrowListener = QtTool.listen_arrows(self._widget, self.receive_arrow)

        return success

    def close(self):
        """
            method used for close the window, open can show it again

                return:
                    bool (False if the window is not opened)
        """
        return QtTool.close_widget(self._widget)

    def set_close_method(self, closeMethod):
        """
            method used for choose the method called when the window is closed, it receives nothing
            (None: nothing is called)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if closeMethod is None or callable(closeMethod):
            self._closeMethod = closeMethod
            success = True

        return success

    def on_close(self):
        """
            method called when the user or the program closes the window

                return:
                    None
        """
        QtTool.execute_method(self._closeMethod)

    """visitor methods"""
    def set_visitor_size(self, width, height):
        """
            method used for show the window in the browser of a visitor (see WebWindow), instead of a screen
            (width, height: size of its screen; if isScrolledByBrowser is True, the window becomes as high as its content, and the browser scrolls it alone. Else it takes the size of the screen, and it scrolls itself)

                return:
                    bool (False if a size is not conform)
        """
        success = False

        if QtTool.check_size_conformity(width) and QtTool.check_size_conformity(height):
            self._isInBrowser = True

            if self.isScrolledByBrowser:
                self._visibleHeight = height

            if self._widget is not None:
                QtTool.resize_widget(self._widget, width, height)
                # called again: Qt says nothing if the new size of the window is the same as the last one
                self.on_resize(*QtTool.get_widget_size(self._widget))

            success = True

        return success

    def get_visible_height(self, height):
        """
            method used for get the height of the screen: the one of the window, except in the browser of a visitor

                return:
                    float (in pixels)
        """
        visibleHeight = height

        if self._visibleHeight > 0:
            visibleHeight = self._visibleHeight

        return visibleHeight

    def get_visitor_layout(self):
        """
            method used for know what the browser of a visitor must do when it scrolls the window
                - fixedWidth: width of the part on the left which does not move (example: a bar)
                - page: name of the page shown, the browser goes back to the top when it changes
                - isScrolled: allow to know if the browser scrolls the window, see isScrolledByBrowser

                return:
                    dict
        """
        return {"fixedWidth": 0, "page": self.get_visitor_page(""), "isScrolled": self.isScrolledByBrowser}

    def get_visitor_page(self, pageName: str):
        """
            method used by get_visitor_layout for get the name of what is shown: a cover hides the page, and the browser must go back to the top for show it

                return:
                    str
        """
        visitorPage = pageName

        if self._cover is not None:
            visitorPage = self._cover.elementName

        return visitorPage

    """cover methods"""
    def show_cover(self, element: GraphicElement):
        """
            method used for show an element above all the window (example: LockScreen): the elements under it can not be touched, and the keyboard can not write in them
            (a second cover takes the place of the first one)

                return:
                    bool (False if the value is not a graphic element, or if the window is not created)
        """
        success = False

        if self.check_attribute_type_conformity(element, GraphicElement) and self._widget is not None:
            self.hide_cover()
            # the user can not write under the cover
            self.hide_keyboard()

            if element.create_widget(self._widget) is not None:
                self._cover = element

                for widget in self.get_covered_widgets():
                    QtTool.enable_widget(widget, False)

                self.place_cover()
                QtTool.raise_widget(element.get_widget())
                success = True

        return success

    def hide_cover(self):
        """
            method used for remove the cover: the window can be used again

                return:
                    bool (False if there is no cover)
        """
        success = False

        if self._cover is not None:
            self._cover.remove_widget()
            self._cover = None

            for widget in self.get_covered_widgets():
                QtTool.enable_widget(widget, True)

            success = True

        return success

    def get_cover(self):
        """
            method used for get the element shown above all the window

                return:
                    GraphicElement (None if there is no cover)
        """
        return self._cover

    def get_covered_widgets(self):
        """
            method used for get the widgets which can not be used under a cover, a daughter adds its own ones

                return:
                    list of QtDrawnWidget
        """
        return [self._scrollArea]

    def place_cover(self):
        """
            method used for give all the window to the cover, called when the size changes

                return:
                    None
        """
        if self._cover is not None:
            self._cover.move_widget((0, 0, *QtTool.get_widget_size(self._widget)))

    """keyboard methods"""
    def show_keyboard(self, keyboard: GraphicElement, field):
        """
            method used for show a keyboard at the bottom of the window (see VirtualKeyboard), the content goes up if the field is under it
            (field: where the user writes, a QLineEdit of this window)

                return:
                    bool (False if a value is not conform, or if the window is not created)
        """
        success = False

        if isinstance(keyboard, GraphicElement.get_element_class("VirtualKeyboard")) and self._widget is not None and self._isInBrowser == False:
            if QtTool.check_widget_conformity(field) and self._widget.isAncestorOf(field):
                if self._keyboard is not keyboard:
                    self.hide_keyboard()
                    self._keyboard = keyboard

                if keyboard.get_widget() is None:
                    keyboard.create_widget(self._widget)

                keyboard.set_field(field)
                # the content takes back its place, then it is moved for the new field
                self.on_resize(*QtTool.get_widget_size(self._widget))
                success = True

        return success

    def hide_keyboard(self):
        """
            method used for remove the keyboard: the content takes back its place

                return:
                    bool (False if there is no keyboard)
        """
        success = False

        if self._keyboard is not None:
            self._keyboard.remove_widget()
            self._keyboard = None
            self.on_resize(*QtTool.get_widget_size(self._widget))
            success = True

        return success

    def get_keyboard(self):
        """
            method used for get the keyboard shown at the bottom of the window

                return:
                    VirtualKeyboard (None if there is no keyboard)
        """
        return self._keyboard

    def place_keyboard(self):
        """
            method used by on_resize for place the keyboard above all the elements, and move the content: the field is always visible

                return:
                    None
        """
        if self._keyboard is not None:
            width, height = QtTool.get_widget_size(self._widget)
            keyboardHeight = self._keyboard.get_keyboard_height(height)
            self._keyboard.move_widget((0, height - keyboardHeight, width, keyboardHeight))
            QtTool.raise_widget(self._keyboard.get_widget())
            QtTool.show_field_above(self._widget, self._keyboard.get_field(), height - keyboardHeight, GraphicElement.scale(KEYBOARD_FIELD_MARGIN))

    def set_arrow_method(self, arrowMethod):
        """
            method used for receive the arrows of the real keyboard: ARROW_LEFT, ARROW_RIGHT, ARROW_UP or ARROW_DOWN
            (not the ones pressed in a text field, nor under a cover: a locked window receives nothing)

                return:
                    bool (False if the class is locked or if the value is not a method, None for remove it)
        """
        success = False

        if self.readOnly == False and (arrowMethod is None or callable(arrowMethod)):
            self._arrowMethod = arrowMethod
            success = True

        return success

    def receive_arrow(self, arrow: str):
        """
            method called when an arrow of the keyboard is pressed

                return:
                    None
        """
        if self._cover is None:
            QtTool.execute_method(self._arrowMethod, arrow)

    """parts methods"""
    def create_parts(self):
        """
            method used for create the background of the window

                return:
                    None
        """
        self.add_part("background", "BackgroundPart", partColor="background", partSecondColor="secondBackground", partRadius=0)

    def place_parts(self, width, height):
        """
            method used for place the background on all the window

                return:
                    None
        """
        self.get_part("background").update({"elementArea": [0, 0, width, height]})

    """place methods"""
    def on_resize(self, width, height):
        """
            method called when the size of the window changes (example: a tablet is turned): the letters, the columns and the places are adapted

                return:
                    None
        """
        QtTool.place_widget(self._scrollArea, (0, 0, width, height))
        scaleIsDifferent = GraphicElement.set_display_scale(width, self.get_visible_height(height))
        self.place_cover()

        if scaleIsDifferent:
            self.redraw_all()
        else:
            self.place_elements()

        self.place_keyboard()

    def get_content_widget(self):
        """
            method used for get the widget which contains the elements: it can be higher than the window

                return:
                    QtDrawnWidget (None if the window is not created)
        """
        return QtTool.get_scroll_content(self._scrollArea)

    def set_content_height(self, height):
        """
            method used by place_elements for give the height needed by the elements: the finger or the wheel of the mouse scrolls the content

                return:
                    None
        """
        QtTool.set_scroll_height(self._scrollArea, height)

        if self._visibleHeight > 0:
            width, windowHeight = QtTool.get_widget_size(self._widget)
            neededHeight = min(math.ceil(max(height, self._visibleHeight)), WEB_MAXIMUM_PAGE_HEIGHT)

            if neededHeight != windowHeight:
                QtTool.resize_widget(self._widget, width, neededHeight)

    def get_content_size(self):
        """
            method used for get the size where the elements are placed: only the visible part, the elements choose then the height of the content

                return:
                    tuple (width, height)
        """
        width, height = GraphicContainer.get_content_size(self)

        return (width, self.get_visible_height(height))

    def get_content_area(self, width, height):
        """
            method used for keep a margin around the elements

                return:
                    tuple
        """
        margin = GraphicElement.get_theme_size("margin")

        return (margin, margin, max(0, width - 2 * margin), max(0, height - 2 * margin))

    """widget methods"""
    def build_widget(self, parentWidget=None):
        """
            method used by create_widget for create the window of Qt
            (parentWidget is not used: a window has no parent)

                return:
                    QtDrawnWidget (None if the window can not be created)
        """
        window = QtTool.create_window(self.windowTitle, self.windowWidth, self.windowHeight, drawMethod=self.draw, closeMethod=self.on_close, resizeMethod=self.on_resize)
        width, height = QtTool.get_widget_size(window)
        self._scrollArea = QtTool.create_scroll_area(window)
        QtTool.place_widget(self._scrollArea, (0, 0, width, height))
        GraphicElement.set_display_scale(width, height)

        return window

    def remove_widget(self):
        """
            method used for remove the window and its elements

                return:
                    bool (False if the window is not created)
        """
        self.hide_cover()
        self.hide_keyboard()
        success = GraphicContainer.remove_widget(self)
        self._scrollArea = None
        # removed by Qt with the window
        self._arrowListener = None

        return success

    def update_widget(self):
        """
            method used for draw the window again, only open and close show or hide it

                return:
                    None
        """
        self.redraw()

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
                for key in ["windowTitle", "windowWidth", "windowHeight", "windowIsFullScreen"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicContainer.update(self, updateData):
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
            superData = GraphicContainer.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'windowTitle': self.windowTitle,
                    'windowWidth': self.windowWidth,
                    'windowHeight': self.windowHeight,
                    'windowIsFullScreen': self.windowIsFullScreen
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
                    self.windowTitle = data['windowTitle']
                    self.windowWidth = data['windowWidth']
                    self.windowHeight = data['windowHeight']
                    self.windowIsFullScreen = data['windowIsFullScreen']

                    if GraphicContainer.from_dict(self, data):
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
            return (f"{GraphicContainer.__str__(self)}\
                windowTitle: {self.windowTitle}\n\
                windowWidth: {self.windowWidth}\n\
                windowHeight: {self.windowHeight}\n\
                windowIsFullScreen: {self.windowIsFullScreen}\n")
        else:
            return NOT_CONFORM_TEXT
