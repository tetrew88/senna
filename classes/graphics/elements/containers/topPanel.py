"""core imports"""
from globalValues import GRAPHIC_ROW_HEIGHT
from globalValues import GRAPHIC_TOP_PANEL_CLOSING_PART
from globalValues import GRAPHIC_TOP_PANEL_COLUMN_WIDTH
from globalValues import GRAPHIC_TOP_PANEL_DARK_OPACITY
from globalValues import GRAPHIC_TOP_PANEL_DURATION
from globalValues import GRAPHIC_TOP_PANEL_GRIP
from globalValues import GRAPHIC_TOP_PANEL_MAXIMUM_HEIGHT
from globalValues import GRAPHIC_TOP_PANEL_ROW_HEIGHT
from globalValues import GRAPHIC_TOP_PANEL_SECTIONS_SCALE
from globalValues import GRAPHIC_TOP_PANEL_WIDTH
from classes.graphics.elements.containers.elementGrid import ElementGrid
from classes.graphics.elements.containers.graphicContainer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of top panel"
BASIC_CLASS_DESCRIPTION = "panel which comes from the top of the window, above the page: notifications, quick settings..."

class TopPanel(GraphicContainer):
    """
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

                top panel informations:
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TopPanel)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TopPanel)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TopPanel)

                opening methods:
                    set_close_method: method used for choose the method called when the panel has gone back up, it receives nothing (example: hide_cover of the window) (return: bool (False if the value is not a method))
                    open_panel: method used for make the panel go down (return: None)
                    close_panel: method used for make the panel go up, then call the closeMethod (return: None)
                    end_closing: method called when the panel is no longer visible (return: None)
                    move_to: method used for move the panel softly from its place (return: None)
                    get_visible_part: method used for know where the panel is (return: float (0: above the window, 1: completely opened))
                    set_visible_part: method used for place the panel during its movement (visiblePart: from 0 to 1) (return: None)

                place methods:
                    get_panel_columns: method used for know how many sections are side by side (return: int)
                    get_panel_width: method used for get the width of the panel, in the middle of a very large screen (width: of the window) (return: float (in pixels))
                    get_sections_heights: method used for get the height needed by each section (width: of the window) (return: list(float))
                    get_section_height: method used for get the height needed by a section: a grid calculates it from its lines, another element gives its elementRows (return: float (in pixels))
                    get_panel_height: method used for get the height of the panel: the one of its sections, never more than a part of the window (return: float (in pixels))
                    place_elements: method used for place the sections: they follow the movement of the panel (return: None)

                parts methods:
                    create_parts: method used for create the dark color above the window, the background of the panel and the line which closes it (return: None)
                    place_parts: method used for place the background: its top stays outside of the window, only its two corners of the bottom are round (return: None)

                touch methods:
                    on_press: method called when the finger arrives on the panel, outside of its sections (return: None)
                    on_drag: method called at each movement: the panel follows the finger which goes up (return: None)
                    on_release: method called when the finger leaves: the panel closes if it was pushed enough, else it comes back (return: None)
                    on_tap: method called after a short touch: on the line or outside of the panel, it closes (return: None)
                    is_on_section: method used for know if a point of the panel is on one of its sections (return: bool)

                widget methods:
                    remove_widget: method used for remove the panel from the window: its movement stops (return: bool (False if the panel has no widget))
    """

    # the finger and the mouse are received by the empty places of the panel
    isTouchable = True

    # place of the panel, movement and touch in progress, never saved
    _visiblePart = 0
    _isClosing = False
    _animation = None
    _startPoint = None
    _closeMethod = None

    def __init__(self, containerColumns: int = 0, containerSpacing: int = 12, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "TopPanel", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TopPanel", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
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
        except Exception as error:
            raise error

    ###methods###
    """opening methods"""
    def set_close_method(self, closeMethod):
        """
            method used for choose the method called when the panel has gone back up, it receives nothing (example: hide_cover of the window)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if closeMethod is None or callable(closeMethod):
            self._closeMethod = closeMethod
            success = True

        return success

    def open_panel(self):
        """
            method used for make the panel go down

                return:
                    None
        """
        self._isClosing = False
        self.move_to(1)

    def close_panel(self):
        """
            method used for make the panel go up, then call the closeMethod

                return:
                    None
        """
        if self._isClosing == False:
            self._isClosing = True
            self.move_to(0, self.end_closing)

    def end_closing(self):
        """
            method called when the panel is no longer visible

                return:
                    None
        """
        # later: the panel is never removed during its own movement
        QtTool.call_in_window(self._closeMethod)

    def move_to(self, visiblePart, endMethod=None):
        """
            method used for move the panel softly from its place

                return:
                    None
        """
        QtTool.stop_animation(self._animation)
        self._animation = QtTool.start_animation(self.set_visible_part, self._visiblePart, visiblePart, GRAPHIC_TOP_PANEL_DURATION, endMethod)

    def get_visible_part(self):
        """
            method used for know where the panel is

                return:
                    float (0: above the window, 1: completely opened)
        """
        return self._visiblePart

    def set_visible_part(self, visiblePart):
        """
            method used for place the panel during its movement (visiblePart: from 0 to 1)

                return:
                    None
        """
        self._visiblePart = min(1, max(0, visiblePart))
        self.redraw()
        self.place_elements()

    """place methods"""
    def get_panel_columns(self, width):
        """
            method used for know how many sections are side by side

                return:
                    int
        """
        return max(1, min(len(self.get_elements()), int(self.get_panel_width(width) // GraphicElement.scale(GRAPHIC_TOP_PANEL_COLUMN_WIDTH))))

    def get_panel_width(self, width):
        """
            method used for get the width of the panel, in the middle of a very large screen (width: of the window)

                return:
                    float (in pixels)
        """
        return min(width, GraphicElement.scale(GRAPHIC_TOP_PANEL_WIDTH))

    def get_sections_heights(self, width):
        """
            method used for get the height needed by each section (width: of the window)

                return:
                    list(float)
        """
        sectionWidth = self.get_panel_width(width) / self.get_panel_columns(width)

        return [self.get_section_height(element, sectionWidth) for element in self.get_elements().values()]

    def get_section_height(self, element: GraphicElement, width):
        """
            method used for get the height needed by a section: a grid calculates it from its lines, another element gives its elementRows

                return:
                    float (in pixels)
        """
        height = element.elementRows * GraphicElement.scale(GRAPHIC_ROW_HEIGHT)

        if self.check_attribute_type_conformity(element, ElementGrid):
            rowHeight = GraphicElement.scale(GRAPHIC_TOP_PANEL_ROW_HEIGHT)
            height = element.get_rows_count(width, rowHeight) * rowHeight * GRAPHIC_TOP_PANEL_SECTIONS_SCALE

        return height

    def get_panel_height(self, width, height):
        """
            method used for get the height of the panel: the one of its sections, never more than a part of the window

                return:
                    float (in pixels)
        """
        columnsCount = self.get_panel_columns(width)
        heights = self.get_sections_heights(width)
        neededHeight = GraphicElement.scale(GRAPHIC_TOP_PANEL_GRIP)

        # the highest section of each line
        for index in range(0, len(heights), columnsCount):
            neededHeight += max(heights[index:index + columnsCount])

        return min(neededHeight, height * GRAPHIC_TOP_PANEL_MAXIMUM_HEIGHT)

    def place_elements(self):
        """
            method used for place the sections: they follow the movement of the panel

                return:
                    None
        """
        if self.get_widget() is not None and self.get_elements() != {}:
            width, height = QtTool.get_widget_size(self.get_widget())
            columnsCount = self.get_panel_columns(width)
            heights = self.get_sections_heights(width)
            panelHeight = self.get_panel_height(width, height)
            sectionWidth = self.get_panel_width(width) / columnsCount
            left = (width - self.get_panel_width(width)) / 2
            top = (self._visiblePart - 1) * panelHeight
            # a window too small: the lines share what there is
            heightPart = (panelHeight - GraphicElement.scale(GRAPHIC_TOP_PANEL_GRIP)) / max(1, sum(max(heights[index:index + columnsCount]) for index in range(0, len(heights), columnsCount)))

            for index, element in enumerate(self.get_elements().values()):
                lineStart = index - index % columnsCount
                element.move_widget((left + index % columnsCount * sectionWidth, top, sectionWidth, heights[index] * heightPart))

                if index % columnsCount == columnsCount - 1:
                    top += max(heights[lineStart:lineStart + columnsCount]) * heightPart

    """parts methods"""
    def create_parts(self):
        """
            method used for create the dark color above the window, the background of the panel and the line which closes it

                return:
                    None
        """
        self.add_part("dark", "BackgroundPart", partColor="#000000", partRadius=0)
        self.add_part("background", "BackgroundPart", partColor="secondBackground", partSecondColor="background")
        self.add_part("border", "BorderPart")
        self.add_part("line", "BackgroundPart", partColor="quietText")

    def place_parts(self, width, height):
        """
            method used for place the background: its top stays outside of the window, only its two corners of the bottom are round

                return:
                    None
        """
        radius = GraphicElement.scale(18)
        gripHeight = GraphicElement.scale(GRAPHIC_TOP_PANEL_GRIP)
        lineWidth = GraphicElement.scale(60)
        lineHeight = GraphicElement.scale(4)
        panelWidth = self.get_panel_width(width)
        panelHeight = self.get_panel_height(width, height)
        bottom = self._visiblePart * panelHeight
        area = [(width - panelWidth) / 2, bottom - panelHeight - radius, panelWidth, panelHeight + radius]

        self.get_part("dark").update({"elementArea": [0, 0, width, height], "partOpacity": round(GRAPHIC_TOP_PANEL_DARK_OPACITY * self._visiblePart)})
        self.get_part("background").update({"elementArea": area, "partRadius": radius})
        self.get_part("border").update({"elementArea": area, "partRadius": radius})
        self.get_part("line").update({"elementArea": [(width - lineWidth) / 2, bottom - (gripHeight + lineHeight) / 2, lineWidth, lineHeight], "partRadius": lineHeight / 2})

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives on the panel, outside of its sections

                return:
                    None
        """
        self._startPoint = point

    def on_drag(self, point: tuple):
        """
            method called at each movement: the panel follows the finger which goes up

                return:
                    None
        """
        if self._startPoint is not None and self._isClosing == False:
            panelHeight = self.get_panel_height(*QtTool.get_widget_size(self.get_widget()))

            if panelHeight > 0:
                QtTool.stop_animation(self._animation)
                self.set_visible_part(1 + (point[1] - self._startPoint[1]) / panelHeight)

    def on_release(self, point: tuple):
        """
            method called when the finger leaves: the panel closes if it was pushed enough, else it comes back

                return:
                    None
        """
        if self._startPoint is not None and self._isClosing == False and self._visiblePart < 1:
            if self._visiblePart < GRAPHIC_TOP_PANEL_CLOSING_PART:
                self.close_panel()
            else:
                self.open_panel()

        self._startPoint = None

    def on_tap(self, point: tuple):
        """
            method called after a short touch: on the line or outside of the panel, it closes
            (on an empty place of a section, it stays opened: the finger can miss a button)

                return:
                    None
        """
        if self.is_on_section(point) == False:
            self.close_panel()

    def is_on_section(self, point: tuple):
        """
            method used for know if a point of the panel is on one of its sections

                return:
                    bool
        """
        isOnSection = False

        for element in self.get_elements().values():
            left, top, width, height = QtTool.get_widget_area(element.get_widget())

            if left <= point[0] < left + width and top <= point[1] < top + height:
                isOnSection = True

        return isOnSection

    """widget methods"""
    def remove_widget(self):
        """
            method used for remove the panel from the window: its movement stops

                return:
                    bool (False if the panel has no widget)
        """
        QtTool.stop_animation(self._animation)
        self._animation = None

        return GraphicContainer.remove_widget(self)
