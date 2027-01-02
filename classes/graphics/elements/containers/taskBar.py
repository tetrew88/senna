"""extra import"""
import os

"""core imports"""
from globalValues import GRAPHIC_SHORTCUT_PREFIX
from globalValues import GRAPHIC_TASK_BAR_BUTTON_SIZE
from globalValues import GRAPHIC_TASK_BAR_PLACES
from globalValues import GRAPHIC_TASK_BAR_ALIGNMENTS
from globalValues import GRAPHIC_TASK_BAR_SIDES
from globalValues import GRAPHIC_TASK_BAR_SPACE
from globalValues import GRAPHIC_VECTOR_EXTENSION
from globalValues import TOUCH_LONG_PRESS
from classes.graphics.elements.containers.sideBar import *

"""basic values"""
BASIC_DESCRIPTION = "instance of task bar"
BASIC_CLASS_DESCRIPTION = "floating bar with the pages of a window and the shortcuts chosen by the user"

class TaskBar(SideBar):
    """
        floating bar with the pages of a window and the shortcuts chosen by the user:

            order of the buttons: the pages, a line, the shortcuts, the pages of the place "middle", then at the end of the bar the pages of the place "end"

            a long touch on a shortcut moves it, a quick movement to the edge hides the bar

            the bar is created and placed by TaskBarWindow

            heritage:
                MainClass
                GraphicElement
                GraphicContainer
                SideBar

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
                barSide: str
                barAlignment: str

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

                task bar informations:
                    barSide: side of the window where the bar is: left or bottom (str)
                    barAlignment: place of the pages and of the shortcuts in the bar: start (left, or top on the side of the window), center or end (str)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TaskBar)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TaskBar)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TaskBar)
                    check_shortcut_conformity: method used for check if a value is the description of a shortcut: {"name", "icon", "color", "isRunning"} (return: bool)
                    get_icon_values: method used for know how a button shows an icon: a vector picture, or a character (return: dict (attributes of IconButton))

                check methods:
                    check_barSide_conformity: method used for check the barSide attribute conformity (return: bool)
                    check_barAlignment_conformity: method used for check the barAlignment attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the background of the bar, and the line before the shortcuts (return: None)
                    place_parts: method used for place the background, and the line between the pages and the shortcuts (return: None)

                pages methods:
                    set_pages: method used for create one button for each page which has an icon, the shortcuts do not change (return: None)
                    set_page_place: method used for choose where the button of a page is: "start", "middle" (after the shortcuts) or "end" (end of the bar) (return: bool (False if the place is unknown))
                    set_page_text: method used for write a short text in a circle above the icon of a page, for example a number of messages ("" for remove it) (return: bool (False if the page has no button))
                    create_button: method used for create a button of the bar: a quick movement to the edge of the window hides the bar (return: TaskBarButton)
                    hide_from_side: method called after a quick movement on a button: the bar only disappears by its own edge (return: None)

                shortcuts methods:
                    set_shortcuts: method used for show the shortcuts of the user, in the order of the list, in place of the old ones (return: bool (False if a shortcut is not conform or if a name is used two times: the bar does not change))
                    get_shortcuts_names: method used for get the names of the shortcuts, in the order of the bar (return: list of str)
                    set_shortcut_state: method used for show or hide the green light of a shortcut (return: bool (False if the shortcut is unknown))
                    set_order_method: method used for choose the method called when the user has moved a shortcut: it receives the names in their new order (return: bool (False if the value is not a method))
                    move_shortcut: method called when the user moves a shortcut: its button follows the finger, the other ones leave it their place (return: None)
                    change_order: method used by move_shortcut for change the order of the buttons of the shortcuts (return: None)

                place methods:
                    get_places: method used for know where each button goes (return: dict ({place: list of names}, the places are "start", "shortcuts", "middle" and "end"))
                    place_elements: method used for place the buttons along the bar: they are square, and smaller if the bar is too short (return: None)
                    get_first_position: method used by place_elements for know where the group of the pages and of the shortcuts begins, see barAlignment (return: float (in pixels))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # methods of the program, places of the pages, places of the buttons and of the line, button under the finger, never saved
    _changeMethod = None
    _orderMethod = None
    _pagesPlaces = {}
    _buttonsAreas = {}
    _lineArea = (0, 0, 0, 0)
    _movedName = ""

    def __init__(self, barSide: str = "left", barAlignment: str = "start", containerColumns: int = 0, containerSpacing: int = GRAPHIC_TASK_BAR_SPACE, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "TaskBar", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TaskBar", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SideBar.__init__(self,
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

            if barSide in GRAPHIC_TASK_BAR_SIDES:
                if barAlignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
                    self._barSide = barSide
                    self._barAlignment = barAlignment
                else:
                    raise TypeError("barAlignment must be start, center or end")
            else:
                raise TypeError("barSide must be left or bottom")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_shortcut_conformity(shortcut: dict):
        """
            method used for check if a value is the description of a shortcut: {"name", "icon", "color", "isRunning"}
            (icon: path of a picture, or a character)

                return:
                    bool
        """
        shortcutIsConform = False

        if TaskBar.check_attribute_type_conformity(shortcut, dict) and set(shortcut.keys()) == {"name", "icon", "color", "isRunning"}:
            if TaskBar.check_attribute_type_conformity(shortcut["name"], str) and shortcut["name"] != "" and TaskBar.check_attribute_type_conformity(shortcut["icon"], str):
                shortcutIsConform = GraphicElement.check_color_name_conformity(shortcut["color"]) and TaskBar.check_attribute_type_conformity(shortcut["isRunning"], bool)

        return shortcutIsConform

    @staticmethod
    def get_icon_values(icon: str):
        """
            method used for know how a button shows an icon: a vector picture, or a character

                return:
                    dict (attributes of IconButton)
        """
        values = {"buttonIcon": icon, "buttonPicturePath": ""}

        if os.path.isabs(icon) or icon.lower().endswith(GRAPHIC_VECTOR_EXTENSION):
            values = {"buttonIcon": "", "buttonPicturePath": icon}

        return values

    ###Properties###
    @property
    def barSide(self):
        return self._barSide

    @barSide.setter
    def barSide(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_TASK_BAR_SIDES:
                self._barSide = value
                self.update_update_informations()
            else:
                raise TypeError("barSide must be left or bottom")
        else:
            raise PermissionError("readOnly class")

    @property
    def barAlignment(self):
        return self._barAlignment

    @barAlignment.setter
    def barAlignment(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_TASK_BAR_ALIGNMENTS:
                self._barAlignment = value
                self.update_update_informations()
            else:
                raise TypeError("barAlignment must be start, center or end")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_barSide_conformity(self):
        """
            method used for check the barSide attribute conformity

                return:
                    bool
        """
        barSideIsConform = False

        if self.barSide in GRAPHIC_TASK_BAR_SIDES:
            barSideIsConform = True

        return barSideIsConform

    def check_barAlignment_conformity(self):
        """
            method used for check the barAlignment attribute conformity

                return:
                    bool
        """
        barAlignmentIsConform = False

        if self.barAlignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
            barAlignmentIsConform = True

        return barAlignmentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if SideBar.check_attributes_conformity(self):
            if all([self.check_barSide_conformity(),
                    self.check_barAlignment_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the background of the bar, and the line before the shortcuts

                return:
                    None
        """
        self.add_part("background", "BackgroundPart", partSecondColor="secondCard")
        self.add_part("border", "BorderPart", partIsForced=True)
        self.add_part("line", "BackgroundPart", partColor="line", partRadius=0)

    def place_parts(self, width, height):
        """
            method used for place the background, and the line between the pages and the shortcuts

                return:
                    None
        """
        radius = min(width, height) * 0.36

        for name in ["background", "border"]:
            self.get_part(name).update({"elementArea": [0, 0, width, height], "partRadius": radius})

        self.get_part("line").update({"elementArea": list(self._lineArea), "elementIsVisible": self._lineArea[2] > 0})

    """pages methods"""
    def set_pages(self, pages: list, currentPage: str, changeMethod):
        """
            method used for create one button for each page which has an icon, the shortcuts do not change
            (changeMethod: receives the name of the touched page, GRAPHIC_MENU_NAME after a quick movement which hides the bar)

                return:
                    None
        """
        self._changeMethod = changeMethod
        shortcuts = [button for name, button in self.get_elements().items() if name.startswith(GRAPHIC_SHORTCUT_PREFIX)]
        buttons = []

        for page in pages:
            if page["icon"] != "":
                button = self.create_button(page["name"], page["icon"])
                button.buttonIsMain = page["name"] == currentPage
                button.set_change_method(changeMethod)
                buttons.append(button)

        self.replace_elements(buttons + shortcuts)

    def set_page_place(self, name: str, place: str):
        """
            method used for choose where the button of a page is: "start", "middle" (after the shortcuts) or "end" (end of the bar)

                return:
                    bool (False if the place is unknown)
        """
        success = False

        if self.check_attribute_type_conformity(name, str) and place in GRAPHIC_TASK_BAR_PLACES:
            # a copy: the places of another bar do not change
            self._pagesPlaces = {**self._pagesPlaces, name: place}
            self.place_elements()
            success = True

        return success

    def set_page_text(self, name: str, text: str):
        """
            method used for write a short text in a circle above the icon of a page, for example a number of messages ("" for remove it)

                return:
                    bool (False if the page has no button)
        """
        success = False
        button = self.get_elements().get(name)

        if button is not None and self.check_attribute_type_conformity(text, str):
            # drawn again only if it changed
            self.change_element(button, "buttonBadge", text)
            success = True

        return success

    def create_button(self, name: str, icon: str):
        """
            method used for create a button of the bar: a quick movement to the edge of the window hides the bar

                return:
                    TaskBarButton
        """
        button = GraphicElement.get_element_class("TaskBarButton")(elementName=name, buttonSide=self.barSide, readOnly=False, **TaskBar.get_icon_values(icon))

        for side, gesture in {"left": TOUCH_SWIPES["left"], "bottom": TOUCH_SWIPES["down"]}.items():
            # side=side: the one of this turn
            button.set_gesture_method(gesture, lambda element, side=side: self.hide_from_side(side))

        return button

    def hide_from_side(self, side: str):
        """
            method called after a quick movement on a button: the bar only disappears by its own edge

                return:
                    None
        """
        if side == self.barSide:
            QtTool.execute_method(self._changeMethod, GRAPHIC_MENU_NAME)

    """shortcuts methods"""
    def set_shortcuts(self, shortcuts: list, touchMethod, informationsMethod=None):
        """
            method used for show the shortcuts of the user, in the order of the list, in place of the old ones
                - shortcuts: see check_shortcut_conformity
                - touchMethod: receives the name of the touched shortcut
                - informationsMethod: receives the name of the shortcut after a long touch (None: nothing)

                return:
                    bool (False if a shortcut is not conform or if a name is used two times: the bar does not change)
        """
        success = False

        if self.check_attribute_type_conformity(shortcuts, list) and all(TaskBar.check_shortcut_conformity(shortcut) for shortcut in shortcuts):
            if len({shortcut["name"] for shortcut in shortcuts}) == len(shortcuts):
                pages = [button for name, button in self.get_elements().items() if name.startswith(GRAPHIC_SHORTCUT_PREFIX) == False]
                buttons = []

                for shortcut in shortcuts:
                    button = self.create_button(GRAPHIC_SHORTCUT_PREFIX + shortcut["name"], shortcut["icon"])
                    button.update({"buttonTileColor": shortcut["color"], "buttonIsRunning": shortcut["isRunning"]})
                    # name=name: the name of this turn, not the one of the last turn
                    button.set_change_method(lambda value, name=shortcut["name"]: QtTool.execute_method(touchMethod, name))
                    button.set_gesture_method(TOUCH_LONG_PRESS, lambda element, name=shortcut["name"]: QtTool.execute_method(informationsMethod, name))
                    button.set_move_method(self.move_shortcut)
                    buttons.append(button)

                success = self.replace_elements(pages + buttons)

        return success

    def get_shortcuts_names(self):
        """
            method used for get the names of the shortcuts, in the order of the bar

                return:
                    list of str
        """
        return [name[len(GRAPHIC_SHORTCUT_PREFIX):] for name in self.get_elements() if name.startswith(GRAPHIC_SHORTCUT_PREFIX)]

    def set_shortcut_state(self, name: str, isRunning: bool):
        """
            method used for show or hide the green light of a shortcut

                return:
                    bool (False if the shortcut is unknown)
        """
        success = False
        button = self.get_elements().get(GRAPHIC_SHORTCUT_PREFIX + name)

        if button is not None and self.check_attribute_type_conformity(isRunning, bool):
            self.change_element(button, "buttonIsRunning", isRunning)
            success = True

        return success

    def set_order_method(self, orderMethod):
        """
            method used for choose the method called when the user has moved a shortcut: it receives the names in their new order

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if orderMethod is None or callable(orderMethod):
            self._orderMethod = orderMethod
            success = True

        return success

    def move_shortcut(self, button: GraphicElement, point):
        """
            method called when the user moves a shortcut: its button follows the finger, the other ones leave it their place
            (point: place of the finger in the button, None at the end of the movement)

                return:
                    None
        """
        if point is None:
            self._movedName = ""
            self.place_elements()
            QtTool.execute_method(self._orderMethod, self.get_shortcuts_names())
        elif button.elementName in self._buttonsAreas:
            # index of the direction of the bar: 0 from the left to the right, 1 from the top to the bottom
            direction = 0 if self.barSide == "bottom" else 1
            left, top, width, height = self._buttonsAreas[button.elementName]
            size = (width, height)[direction]
            place = (left, top)[direction] + point[direction] - size / 2
            names = [name for name in self.get_elements() if name.startswith(GRAPHIC_SHORTCUT_PREFIX)]
            otherNames = [name for name in names if name != button.elementName]
            # an other shortcut leaves its place when the center of the moved one passes its own center
            newIndex = len([name for name in otherNames if self._buttonsAreas[name][direction] < place])
            self._movedName = button.elementName
            self.change_order(otherNames[:newIndex] + [button.elementName] + otherNames[newIndex:])
            self.place_elements()
            area = [left, top, width, height]
            area[direction] = place
            self._buttonsAreas[button.elementName] = tuple(area)
            button.move_widget(tuple(area))
            QtTool.raise_widget(button.get_widget())

    def change_order(self, names: list):
        """
            method used by move_shortcut for change the order of the buttons of the shortcuts

                return:
                    None
        """
        elements = self.get_elements()
        pages = [element for name, element in elements.items() if name not in names]
        self._elements = {element.elementName: element for element in pages + [elements[name] for name in names]}

    """place methods"""
    def get_places(self):
        """
            method used for know where each button goes

                return:
                    dict ({place: list of names}, the places are "start", "shortcuts", "middle" and "end")
        """
        places = {"start": [], "shortcuts": [], "middle": [], "end": []}

        for name in self.get_elements():
            if name.startswith(GRAPHIC_SHORTCUT_PREFIX):
                places["shortcuts"].append(name)
            else:
                places[self._pagesPlaces.get(name, "start")].append(name)

        return places

    def get_first_position(self, length, margin, step, endCount: int, lineSpace):
        """
            method used by place_elements for know where the group of the pages and of the shortcuts begins, see barAlignment
                - length: of the bar
                - step: size of a button with the space after it
                - endCount: number of pages placed at the end of the bar, the group stays before them

                return:
                    float (in pixels)
        """
        groupLength = (len(self.get_elements()) - endCount) * step + lineSpace
        lastPosition = length - margin - endCount * step - groupLength
        position = margin

        if self.barAlignment == "center":
            # in the center of the bar, or as near as possible if the pages of the end need the place
            position = min((length - groupLength + GraphicElement.scale(self.containerSpacing)) / 2, lastPosition)
        elif self.barAlignment == "end":
            position = lastPosition

        return max(margin, position)

    def place_elements(self):
        """
            method used for place the buttons along the bar: they are square, and smaller if the bar is too short

                return:
                    None
        """
        width, height = QtTool.get_widget_size(self.get_widget())
        elements = self.get_elements()

        if elements != {} and min(width, height) > 0:
            isBottom = self.barSide == "bottom"
            length, thickness = (height, width)

            if isBottom:
                length, thickness = (width, height)

            places = self.get_places()
            spacing = GraphicElement.scale(self.containerSpacing)
            # the line takes the place of a space, and the buttons stay far from the round corners
            lineSpace = 0

            if places["shortcuts"] + places["middle"] != [] and places["start"] != []:
                lineSpace = 2 * spacing

            # the line is centered with the buttons, the pages of the end never move
            margin = thickness * 0.14
            size = (length - 2 * margin - lineSpace + spacing) / len(elements) - spacing
            size = max(0, min(size, GraphicElement.scale(GRAPHIC_TASK_BAR_BUTTON_SIZE), thickness - 4))
            positions = {}
            position = self.get_first_position(length, margin, size + spacing, len(places["end"]), lineSpace)
            self._lineArea = (0, 0, 0, 0)

            for index, name in enumerate(places["start"] + places["shortcuts"] + places["middle"]):
                if lineSpace > 0 and index == len(places["start"]):
                    lineArea = ((thickness - size / 2) / 2, position + lineSpace / 2 - spacing / 2, size / 2, 1)
                    self._lineArea = (lineArea[1], lineArea[0], 1, lineArea[2]) if isBottom else lineArea
                    position += lineSpace

                positions[name] = position
                position += size + spacing

            position = length - margin - len(places["end"]) * (size + spacing) + spacing

            for name in places["end"]:
                positions[name] = position
                position += size + spacing

            for name, position in positions.items():
                # the button takes all the thickness of the bar: its mark is on the edge
                area = (0, position, thickness, size)

                if isBottom:
                    area = (position, 0, size, thickness)

                self.change_element(elements[name], "buttonSide", self.barSide)

                # the moved button stays under the finger
                if name != self._movedName:
                    self._buttonsAreas = {**self._buttonsAreas, name: area}
                    elements[name].move_widget(area)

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
                for key in ["barSide", "barAlignment"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if SideBar.update(self, updateData):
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
            superData = SideBar.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'barSide': self.barSide,
                    'barAlignment': self.barAlignment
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
                    self.barSide = data['barSide']
                    self.barAlignment = data['barAlignment']

                    if SideBar.from_dict(self, data):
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
            return (f"{SideBar.__str__(self)}\
                barSide: {self.barSide}\n\
                barAlignment: {self.barAlignment}\n")
        else:
            return NOT_CONFORM_TEXT
