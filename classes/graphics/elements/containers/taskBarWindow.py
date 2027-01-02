"""core imports"""
from globalValues import GRAPHIC_TASK_BAR_PLACES
from globalValues import GRAPHIC_TASK_BAR_ALIGNMENTS
from globalValues import GRAPHIC_TASK_BAR_SIDES
from globalValues import GRAPHIC_TASK_BAR_WIDTH
from classes.graphics.elements.containers.pagedWindow import *
from classes.graphics.elements.containers.taskBar import TaskBar

"""basic values"""
BASIC_DESCRIPTION = "instance of task bar window"
BASIC_CLASS_DESCRIPTION = "window with several pages and a floating task bar, where the user adds its own shortcuts"

class TaskBarWindow(PagedWindow):
    """
        window with several pages and a floating task bar, where the user adds its own shortcuts:

            example:
                window = TaskBarWindow(windowTitle="senna", readOnly=False)
                window.add_page("home", GraphicElement.get_icon_path("house"))
                window.add_page("settings", GraphicElement.get_icon_path("settings"))
                window.set_page_place("settings", "end")
                window.set_shortcuts([{"name": "music", "icon": GraphicElement.get_icon_path("music"), "color": "#ff6b81", "isRunning": False}], openShortcut)

            the bar is on the left or at the bottom (always on the left in the browser of a visitor: the browser scrolls the page under it)

            heritage:
                MainClass
                GraphicElement
                GraphicContainer
                GraphicWindow
                PagedWindow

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
                windowPages: list
                windowPage: str
                sideBarIsVisible: bool
                taskBarSide: str
                taskBarAlignment: str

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

                task bar window informations:
                    taskBarSide: side of the window where the task bar is: left or bottom (str)
                    taskBarAlignment: place of the pages and of the shortcuts in the bar: start (left, or top on the side of the window), center or end (str)
                    windowPages: pages of the window: name, icon, and names of the elements (list of dict) (list)
                    windowPage: name of the page shown (str)
                    sideBarIsVisible: allow to know if the side bar is shown (bool)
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
                    windowTitle: title of the window (str)
                    windowWidth: width at the opening, in pixels (never more than the screen) (int)
                    windowHeight: height at the opening, in pixels (never more than the screen) (int)
                    windowIsFullScreen: allow to use all the screen (example: tablet on a wall) (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TaskBarWindow)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TaskBarWindow)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TaskBarWindow)

                check methods:
                    check_taskBarSide_conformity: method used for check the taskBarSide attribute conformity (return: bool)
                    check_taskBarAlignment_conformity: method used for check the taskBarAlignment attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                task bar methods:
                    get_task_bar_side: method used for get the side where the bar really is: always on the left in the browser of a visitor (return: str)
                    set_task_bar_side: method used for move the bar to another side of the window (return: bool (False if the class is locked or if the side is unknown))
                    set_page_place: method used for choose where the button of a page is in the bar: "start", "middle" (after the shortcuts) or "end" (return: bool (False if the page or the place is unknown))
                    set_shortcuts: method used for show the shortcuts of the user in the bar, before or after the opening of the window (return: bool (False if a shortcut is not conform))
                    give_shortcuts: method used for give the last shortcuts to the bar (return: bool (False if a shortcut is not conform))
                    get_task_bar: method used for get the bar, for change one of its buttons (return: TaskBar (None if the window is not created))
                    set_task_bar_alignment: method used for move the pages and the shortcuts in the bar: "start", "center" or "end" (return: bool (False if the class is locked or if the alignment is unknown))

                place methods:
                    place_side_bar: method used by on_resize for place the bar, or its handle if it is hidden (return: tuple (width taken on the left, height taken at the bottom))

                widget methods:
                    create_side_bar: method used by create_widget for create the task bar (return: TaskBar)
                    create_widget: method used for create the window, its pages, its bar, then the shortcuts (return: QtDrawnWidget (None if the window can not be created))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # places of the pages in the bar, and shortcuts with the methods of the program, never saved
    _pagesPlaces = {}
    _shortcuts = ([], None, None, None)

    def __init__(self, taskBarSide: str = "left", taskBarAlignment: str = "start", windowPages: list = None, windowPage: str = "", sideBarIsVisible: bool = True, windowTitle: str = "", windowWidth: int = GRAPHIC_WINDOW_WIDTH, windowHeight: int = GRAPHIC_WINDOW_HEIGHT, windowIsFullScreen: bool = False, containerColumns: int = 3, containerSpacing: int = 12, containerColumnWidth: int = GRAPHIC_COLUMN_WIDTH, containerRowHeight: int = GRAPHIC_ROW_HEIGHT, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "TaskBarWindow", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TaskBarWindow", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            PagedWindow.__init__(self,
                                 windowPages=windowPages,
                                 windowPage=windowPage,
                                 sideBarIsVisible=sideBarIsVisible,
                                 windowTitle=windowTitle,
                                 windowWidth=windowWidth,
                                 windowHeight=windowHeight,
                                 windowIsFullScreen=windowIsFullScreen,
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

            if taskBarSide in GRAPHIC_TASK_BAR_SIDES:
                if taskBarAlignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
                    self._taskBarSide = taskBarSide
                    self._taskBarAlignment = taskBarAlignment
                else:
                    raise TypeError("taskBarAlignment must be start, center or end")
            else:
                raise TypeError("taskBarSide must be left or bottom")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def taskBarSide(self):
        return self._taskBarSide

    @taskBarSide.setter
    def taskBarSide(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_TASK_BAR_SIDES:
                self._taskBarSide = value
                self.update_update_informations()
            else:
                raise TypeError("taskBarSide must be left or bottom")
        else:
            raise PermissionError("readOnly class")

    @property
    def taskBarAlignment(self):
        return self._taskBarAlignment

    @taskBarAlignment.setter
    def taskBarAlignment(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_TASK_BAR_ALIGNMENTS:
                self._taskBarAlignment = value
                self.update_update_informations()
            else:
                raise TypeError("taskBarAlignment must be start, center or end")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_taskBarSide_conformity(self):
        """
            method used for check the taskBarSide attribute conformity

                return:
                    bool
        """
        taskBarSideIsConform = False

        if self.taskBarSide in GRAPHIC_TASK_BAR_SIDES:
            taskBarSideIsConform = True

        return taskBarSideIsConform

    def check_taskBarAlignment_conformity(self):
        """
            method used for check the taskBarAlignment attribute conformity

                return:
                    bool
        """
        taskBarAlignmentIsConform = False

        if self.taskBarAlignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
            taskBarAlignmentIsConform = True

        return taskBarAlignmentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if PagedWindow.check_attributes_conformity(self):
            if all([self.check_taskBarSide_conformity(),
                    self.check_taskBarAlignment_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """task bar methods"""
    def get_task_bar_side(self):
        """
            method used for get the side where the bar really is: always on the left in the browser of a visitor

                return:
                    str
        """
        side = self.taskBarSide

        if self._visibleHeight > 0:
            side = "left"

        return side

    def set_task_bar_side(self, side: str):
        """
            method used for move the bar to another side of the window

                return:
                    bool (False if the class is locked or if the side is unknown)
        """
        success = False

        if self.readOnly == False and side in GRAPHIC_TASK_BAR_SIDES:
            self.taskBarSide = side
            self.on_resize(*QtTool.get_widget_size(self.get_widget()))
            success = True

        return success

    def set_task_bar_alignment(self, alignment: str):
        """
            method used for move the pages and the shortcuts in the bar: "start", "center" or "end"

                return:
                    bool (False if the class is locked or if the alignment is unknown)
        """
        success = False

        if self.readOnly == False and alignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
            self.taskBarAlignment = alignment
            self.on_resize(*QtTool.get_widget_size(self.get_widget()))
            success = True

        return success

    def set_page_place(self, name: str, place: str):
        """
            method used for choose where the button of a page is in the bar: "start", "middle" (after the shortcuts) or "end"

                return:
                    bool (False if the page or the place is unknown)
        """
        success = False

        if self.get_page(name) is not None and place in GRAPHIC_TASK_BAR_PLACES:
            self._pagesPlaces = {**self._pagesPlaces, name: place}
            success = True

            if self._sideBar is not None:
                self._sideBar.set_page_place(name, place)

        return success

    def set_shortcuts(self, shortcuts: list, touchMethod, orderMethod=None, informationsMethod=None):
        """
            method used for show the shortcuts of the user in the bar, before or after the opening of the window
                - shortcuts: [{"name", "icon", "color", "isRunning"}], see TaskBar
                - touchMethod, informationsMethod: receive the name of the shortcut, after a short or a long touch
                - orderMethod: receives the names in their new order, when the user has moved a shortcut

                return:
                    bool (False if a shortcut is not conform)
        """
        success = False

        if self.check_attribute_type_conformity(shortcuts, list) and all(TaskBar.check_shortcut_conformity(shortcut) for shortcut in shortcuts):
            self._shortcuts = (copy.deepcopy(shortcuts), touchMethod, orderMethod, informationsMethod)
            success = True

            if self._sideBar is not None:
                success = self.give_shortcuts()

        return success

    def give_shortcuts(self):
        """
            method used for give the last shortcuts to the bar

                return:
                    bool (False if a shortcut is not conform)
        """
        shortcuts, touchMethod, orderMethod, informationsMethod = self._shortcuts
        self._sideBar.set_order_method(orderMethod)

        return self._sideBar.set_shortcuts(shortcuts, touchMethod, informationsMethod)

    def get_task_bar(self):
        """
            method used for get the bar, for change one of its buttons

                return:
                    TaskBar (None if the window is not created)
        """
        return self._sideBar

    """place methods"""
    def place_side_bar(self, width, height):
        """
            method used by on_resize for place the bar, or its handle if it is hidden

                return:
                    tuple (width taken on the left, height taken at the bottom)
        """
        margin = GraphicElement.get_theme_size("margin")
        size = GraphicElement.scale(GRAPHIC_TASK_BAR_WIDTH)
        handleSize = GraphicElement.scale(GRAPHIC_HANDLE_SIZE)
        side = self.get_task_bar_side()
        handleArea = (0, 0, handleSize, height)
        barArea = (margin, margin, size, max(0, height - 2 * margin))
        takenPlace = (margin + size, 0)

        if side == "bottom":
            handleArea = ((width - 3 * handleSize) / 2, max(0, height - handleSize), 3 * handleSize, handleSize)
            barArea = (margin, max(0, height - margin - size), max(0, width - 2 * margin), size)
            takenPlace = (0, margin + size)

        self._sideBarHandle.move_widget(handleArea)

        if self.sideBarIsVisible:
            self.change_element(self._sideBar, "barSide", side)
            self.change_element(self._sideBar, "barAlignment", self.taskBarAlignment)
            self._sideBar.move_widget(barArea)
            self._sideBar.place_elements()
        else:
            takenPlace = (0, 0)

        return takenPlace

    """widget methods"""
    def create_side_bar(self):
        """
            method used by create_widget for create the task bar

                return:
                    TaskBar
        """
        taskBar = GraphicElement.get_element_class("TaskBar")(elementName="taskBar", barSide=self.get_task_bar_side(), barAlignment=self.taskBarAlignment, readOnly=False)

        for name, place in self._pagesPlaces.items():
            taskBar.set_page_place(name, place)

        return taskBar

    def create_widget(self, parentWidget=None):
        """
            method used for create the window, its pages, its bar, then the shortcuts

                return:
                    QtDrawnWidget (None if the window can not be created)
        """
        window = PagedWindow.create_widget(self, parentWidget)

        if window is not None:
            self.give_shortcuts()

        return window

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
                for key in ["taskBarSide", "taskBarAlignment"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if PagedWindow.update(self, updateData):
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
            superData = PagedWindow.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'taskBarSide': self.taskBarSide,
                    'taskBarAlignment': self.taskBarAlignment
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
                    self.taskBarSide = data['taskBarSide']
                    self.taskBarAlignment = data['taskBarAlignment']

                    if PagedWindow.from_dict(self, data):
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
            return (f"{PagedWindow.__str__(self)}\
                taskBarSide: {self.taskBarSide}\n\
                taskBarAlignment: {self.taskBarAlignment}\n")
        else:
            return NOT_CONFORM_TEXT
