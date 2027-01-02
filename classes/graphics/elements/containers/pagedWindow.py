"""extra import"""
import copy

"""core imports"""
from globalValues import GRAPHIC_HANDLE_SIZE
from globalValues import GRAPHIC_MENU_NAME
from globalValues import GRAPHIC_SIDE_BAR_WIDTH
from globalValues import GRAPHIC_TOP_HANDLE_HEIGHT
from globalValues import GRAPHIC_TOP_HANDLE_WIDTH
from classes.graphics.elements.containers.graphicWindow import *

"""basic values"""
BASIC_DESCRIPTION = "instance of paged window"
BASIC_CLASS_DESCRIPTION = "window with several pages and a side bar"

class PagedWindow(GraphicWindow):
    """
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

            heritage:
                MainClass
                GraphicElement
                GraphicContainer
                GraphicWindow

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

                paged window informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PagedWindow)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PagedWindow)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PagedWindow)
                    check_pages_conformity: method used for check if a value is a list of pages (return: bool)

                check methods:
                    check_windowPages_conformity: method used for check the windowPages attribute conformity (return: bool)
                    check_windowPage_conformity: method used for check the windowPage attribute conformity (return: bool)
                    check_sideBarIsVisible_conformity: method used for check the sideBarIsVisible attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                pages methods:
                    get_page: method used for get the description of a page (return: dict (None if the name is unknown))
                    add_page: method used for add a page, the first one is shown (return: bool (False if the class is locked, if a value is not conform or if the name is already used))
                    add_page_element: method used for add an element in a page (return: bool (False if the page is unknown, or if the element is refused, see add_element))
                    remove_element: method used for remove an element of the window and of its page (return: bool (False if the class is locked or if the name is unknown))
                    clear_page: method used for remove all the elements of a page (return: bool (False if the class is locked or if the page is unknown))
                    show_page: method used for show a page from its beginning, the elements of the others are hidden (return: bool (False if the class is locked or if the page is unknown))

                side bar methods:
                    set_page_method: method used for choose the method called when the user changes the page or hides the bar, it receives nothing (return: bool (False if the value is not a method))
                    set_hidden_pages: method used for remove the buttons of some pages of the bar, for example the ones that the user is not allowed to open (return: bool (False if the value is not a list of str))
                    show_side_bar: method used for show or hide the bar: the page takes the free place (return: bool (False if the class is locked or if the value is not a bool))
                    receive_page: method called when the user touches a button of the bar (return: None)
                    receive_handle: method called when the user touches the handle of the hidden bar (return: None)
                    update_side_bar: method used for give the pages to the bar (return: None)
                    set_page_text: method used for write a short text under the icon of a page in the bar, for example a number of messages (return: bool (False if the page is not in the bar))
                    set_top_panel_method: method used for show a handle at the top of the window: the method is called when the user pulls it down, it receives nothing (return: bool (False if the value is not a method))

                place methods:
                    on_resize: method called when the size of the window changes: the bar takes its place first, the page takes the rest (return: None)
                    place_side_bar: method used by on_resize for place the bar, or its handle if it is hidden (return: tuple (width taken on the left, height taken at the bottom))
                    get_covered_widgets: method used for get the widgets which can not be used under a cover: the page and the bar (return: list of QtDrawnWidget)
                    get_content_size: method used for get the size of the page, without the bar (return: tuple (width, height))
                    get_visitor_layout: method used for know what the browser of a visitor must do when it scrolls the window: the bar does not move (return: dict (see GraphicWindow))
                    place_top_handle: method used by on_resize for place the handle of the top panel, above the page (return: None)

                widget methods:
                    create_widget: method used for create the window, its elements, then its bar (return: QtDrawnWidget (None if the window can not be created))
                    create_side_bar: method used by create_widget for create the bar, written again by a window which has another bar (return: SideBar)
                    remove_widget: method used for remove the window, its bar and its elements (return: bool (False if the window is not created))
                    redraw_all: method used for place and draw again the window, its bar and its elements (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # bar and handle of the window, method of the program: never saved
    _sideBar = None
    _sideBarHandle = None
    # handle of the panel which comes from the top, see set_top_panel_method
    _topPanelHandle = None
    _topPanelMethod = None
    _pageMethod = None

    # names of the pages without button, see set_hidden_pages, never saved
    _hiddenPages = []

    def __init__(self, windowPages: list = None, windowPage: str = "", sideBarIsVisible: bool = True, windowTitle: str = "", windowWidth: int = GRAPHIC_WINDOW_WIDTH, windowHeight: int = GRAPHIC_WINDOW_HEIGHT, windowIsFullScreen: bool = False, containerColumns: int = 3, containerSpacing: int = 12, containerColumnWidth: int = GRAPHIC_COLUMN_WIDTH, containerRowHeight: int = GRAPHIC_ROW_HEIGHT, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "PagedWindow", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PagedWindow", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicWindow.__init__(self,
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

            # None: a list written in the parameters would be shared by all the instances
            if windowPages is None:
                windowPages = []

            if PagedWindow.check_pages_conformity(windowPages):
                if self.check_attribute_type_conformity(windowPage, str):
                    if self.check_attribute_type_conformity(sideBarIsVisible, bool):
                        self._windowPages = copy.deepcopy(windowPages)
                        self._windowPage = windowPage
                        self._sideBarIsVisible = sideBarIsVisible
                    else:
                        raise TypeError("sideBarIsVisible must be bool")
                else:
                    raise TypeError("windowPage must be str")
            else:
                raise TypeError("windowPages must be a list of pages, see add_page")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_pages_conformity(pages: list):
        """
            method used for check if a value is a list of pages: a name used only one time, an icon, and the names of the elements

                return:
                    bool
        """
        pagesAreConform = PagedWindow.check_attribute_type_conformity(pages, list)
        names = []

        if pagesAreConform:
            for page in pages:
                if PagedWindow.check_attribute_type_conformity(page, dict) == False or set(page.keys()) != {"name", "icon", "elements"}:
                    pagesAreConform = False
                elif PagedWindow.check_attribute_type_conformity(page["name"], str) == False or page["name"] in ["", GRAPHIC_MENU_NAME] or page["name"] in names:
                    pagesAreConform = False
                elif PagedWindow.check_attribute_type_conformity(page["icon"], str) == False or PagedWindow.check_attribute_type_conformity(page["elements"], list) == False:
                    pagesAreConform = False
                elif all(PagedWindow.check_attribute_type_conformity(name, str) for name in page["elements"]) == False:
                    pagesAreConform = False
                else:
                    names.append(page["name"])

        return pagesAreConform

    ###Properties###
    @property
    def windowPages(self):
        # copy: only the methods of the class change the pages
        return copy.deepcopy(self._windowPages)

    @windowPages.setter
    def windowPages(self, value):
        if self.readOnly == False:
            if PagedWindow.check_pages_conformity(value):
                self._windowPages = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("windowPages must be a list of pages, see add_page")
        else:
            raise PermissionError("readOnly class")

    @property
    def windowPage(self):
        return self._windowPage

    @windowPage.setter
    def windowPage(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._windowPage = value
                self.update_update_informations()
            else:
                raise TypeError("windowPage must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def sideBarIsVisible(self):
        return self._sideBarIsVisible

    @sideBarIsVisible.setter
    def sideBarIsVisible(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._sideBarIsVisible = value
                self.update_update_informations()
            else:
                raise TypeError("sideBarIsVisible must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_windowPages_conformity(self):
        """
            method used for check the windowPages attribute conformity

                return:
                    bool
        """
        windowPagesIsConform = False

        if PagedWindow.check_pages_conformity(self.windowPages):
            windowPagesIsConform = True

        return windowPagesIsConform

    def check_windowPage_conformity(self):
        """
            method used for check the windowPage attribute conformity

                return:
                    bool
        """
        windowPageIsConform = False

        if self.check_attribute_type_conformity(self.windowPage, str):
            windowPageIsConform = True

        return windowPageIsConform

    def check_sideBarIsVisible_conformity(self):
        """
            method used for check the sideBarIsVisible attribute conformity

                return:
                    bool
        """
        sideBarIsVisibleIsConform = False

        if self.check_attribute_type_conformity(self.sideBarIsVisible, bool):
            sideBarIsVisibleIsConform = True

        return sideBarIsVisibleIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicWindow.check_attributes_conformity(self):
            if all([self.check_windowPages_conformity(),
                    self.check_windowPage_conformity(),
                    self.check_sideBarIsVisible_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """pages methods"""
    def get_page(self, name: str):
        """
            method used for get the description of a page

                return:
                    dict (None if the name is unknown)
        """
        foundPage = None

        for page in self._windowPages:
            if page["name"] == name:
                foundPage = page

        return foundPage

    def add_page(self, name: str, icon: str = ""):
        """
            method used for add a page, the first one is shown
            (icon: character shown in the bar, "" for a page which is not in the bar)

                return:
                    bool (False if the class is locked, if a value is not conform or if the name is already used)
        """
        success = False
        page = {"name": name, "icon": icon, "elements": []}

        if self.readOnly == False and PagedWindow.check_pages_conformity(self.windowPages + [page]):
            self.windowPages = self.windowPages + [page]

            if self.windowPage == "":
                self.windowPage = name

            self.update_side_bar()
            success = True

        return success

    def add_page_element(self, pageName: str, element: GraphicElement):
        """
            method used for add an element in a page

                return:
                    bool (False if the page is unknown, or if the element is refused, see add_element)
        """
        success = False
        page = self.get_page(pageName)

        if page is not None and self.check_attribute_type_conformity(element, GraphicElement) and element.readOnly == False:
            element.elementIsVisible = pageName == self.windowPage

            if self.add_element(element):
                page["elements"].append(element.elementName)
                success = True

        return success

    def remove_element(self, name: str):
        """
            method used for remove an element of the window and of its page

                return:
                    bool (False if the class is locked or if the name is unknown)
        """
        success = GraphicWindow.remove_element(self, name)

        if success:
            for page in self._windowPages:
                if name in page["elements"]:
                    page["elements"].remove(name)

        return success

    def clear_page(self, pageName: str):
        """
            method used for remove all the elements of a page

                return:
                    bool (False if the class is locked or if the page is unknown)
        """
        success = False
        page = self.get_page(pageName)

        if self.readOnly == False and page is not None:
            for name in page["elements"].copy():
                self.remove_element(name)

            success = True

        return success

    def show_page(self, name: str):
        """
            method used for show a page from its beginning, the elements of the others are hidden

                return:
                    bool (False if the class is locked or if the page is unknown)
        """
        success = False

        if self.readOnly == False and self.get_page(name) is not None:
            self.windowPage = name
            elements = self.get_elements()

            for page in self._windowPages:
                for elementName in page["elements"]:
                    if elementName in elements and elements[elementName].elementIsVisible != (page["name"] == name):
                        elements[elementName].elementIsVisible = page["name"] == name

            if self._sideBar is not None:
                self._sideBar.set_current_page(name)

            self.place_elements()
            QtTool.scroll_to_top(self._scrollArea)
            success = True

        return success

    """side bar methods"""
    def set_page_method(self, pageMethod):
        """
            method used for choose the method called when the user changes the page or hides the bar, it receives nothing
            (example: keep windowPage and sideBarIsVisible for the next start)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if pageMethod is None or callable(pageMethod):
            self._pageMethod = pageMethod
            success = True

        return success

    def set_top_panel_method(self, panelMethod):
        """
            method used for show a handle at the top of the window: the method is called when the user pulls it down, it receives nothing
            (example: a method which shows a TopPanel; None: no handle)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if panelMethod is None or callable(panelMethod):
            self._topPanelMethod = panelMethod

            if self._topPanelHandle is not None:
                self._topPanelHandle.elementIsVisible = panelMethod is not None

            success = True

        return success

    def set_hidden_pages(self, names: list):
        """
            method used for remove the buttons of some pages of the bar, for example the ones that the user is not allowed to open (the other pages have a button)

                return:
                    bool (False if the value is not a list of str)
        """
        success = False

        if self.check_attribute_type_conformity(names, list) and all(self.check_attribute_type_conformity(name, str) for name in names):
            # created again only if it changed: this method can be called regularly
            if set(names) != set(self._hiddenPages):
                self._hiddenPages = names.copy()
                self.update_side_bar()

            success = True

        return success

    def show_side_bar(self, isVisible: bool = True):
        """
            method used for show or hide the bar: the page takes the free place

                return:
                    bool (False if the class is locked or if the value is not a bool)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(isVisible, bool):
            self.sideBarIsVisible = isVisible
            self.on_resize(*QtTool.get_widget_size(self.get_widget()))
            success = True

        return success

    def set_page_text(self, name: str, text: str):
        """
            method used for write a short text under the icon of a page in the bar, for example a number of messages ("" for remove it)

                return:
                    bool (False if the window is not created, or if the page is not in the bar)
        """
        return self._sideBar is not None and self._sideBar.set_page_text(name, text)

    def receive_page(self, name: str):
        """
            method called when the user touches a button of the bar

                return:
                    None
        """
        if name == GRAPHIC_MENU_NAME:
            self.show_side_bar(False)
        else:
            self.show_page(name)

        QtTool.execute_method(self._pageMethod)

    def receive_handle(self, isVisible: bool):
        """
            method called when the user touches the handle of the hidden bar

                return:
                    None
        """
        self.show_side_bar(isVisible)
        QtTool.execute_method(self._pageMethod)

    def update_side_bar(self):
        """
            method used for give the pages to the bar

                return:
                    None
        """
        if self._sideBar is not None:
            pages = [page for page in self.windowPages if page["name"] not in self._hiddenPages]
            self._sideBar.set_pages(pages, self.windowPage, self.receive_page)

    """place methods"""
    def on_resize(self, width, height):
        """
            method called when the size of the window changes: the bar takes its place first, the page takes the rest

                return:
                    None
        """
        # in the browser of a visitor, the bar takes the height of its screen, and the page the height of its content
        visibleHeight = self.get_visible_height(height)
        scaleIsDifferent = GraphicElement.set_display_scale(width, visibleHeight)
        barWidth, barHeight = (0, 0)

        if self._sideBar is not None:
            self._sideBar.elementIsVisible = self.sideBarIsVisible
            self._sideBarHandle.elementIsVisible = self.sideBarIsVisible == False
            barWidth, barHeight = self.place_side_bar(width, visibleHeight)

        QtTool.place_widget(self._scrollArea, (barWidth, 0, max(0, width - barWidth), max(0, height - barHeight)))
        self.place_top_handle(width)
        self.place_cover()

        if scaleIsDifferent:
            self.redraw_all()
        else:
            self.place_elements()

        self.place_keyboard()

    def place_side_bar(self, width, height):
        """
            method used by on_resize for place the bar, or its handle if it is hidden
            (width, height: visible size of the window)

                return:
                    tuple (width taken on the left, height taken at the bottom)
        """
        margin = GraphicElement.get_theme_size("margin")
        barWidth = 0
        self._sideBarHandle.move_widget((0, 0, GraphicElement.scale(GRAPHIC_HANDLE_SIZE), height))

        if self.sideBarIsVisible:
            size = GraphicElement.scale(GRAPHIC_SIDE_BAR_WIDTH)
            barWidth = size + margin / 2
            self._sideBar.move_widget((margin / 2, margin, size, max(0, height - 2 * margin)))
            self._sideBar.place_elements()

        return (barWidth, 0)

    def place_top_handle(self, width):
        """
            method used by on_resize for place the handle of the top panel, above the page
            (width: of the window)

                return:
                    None
        """
        if self._topPanelHandle is not None:
            handleWidth = min(width, GraphicElement.scale(GRAPHIC_TOP_HANDLE_WIDTH))
            self._topPanelHandle.move_widget(((width - handleWidth) / 2, 0, handleWidth, GraphicElement.scale(GRAPHIC_TOP_HANDLE_HEIGHT)))

    def get_covered_widgets(self):
        """
            method used for get the widgets which can not be used under a cover: the page and the bar

                return:
                    list of QtDrawnWidget
        """
        widgets = GraphicWindow.get_covered_widgets(self)

        if self._sideBar is not None:
            widgets += [self._sideBar.get_widget(), self._sideBarHandle.get_widget(), self._topPanelHandle.get_widget()]

        return widgets

    def get_content_size(self):
        """
            method used for get the size of the page, without the bar

                return:
                    tuple (width, height)
        """
        width, height = QtTool.get_widget_size(self._scrollArea)

        return (width, self.get_visible_height(height))

    def get_visitor_layout(self):
        """
            method used for know what the browser of a visitor must do when it scrolls the window: the bar does not move

                return:
                    dict (see GraphicWindow)
        """
        fixedWidth = 0

        if self.sideBarIsVisible and self.isScrolledByBrowser:
            fixedWidth = QtTool.get_widget_size(self._widget)[0] - QtTool.get_widget_size(self._scrollArea)[0]

        return {"fixedWidth": fixedWidth, "page": self.get_visitor_page(self.windowPage), "isScrolled": self.isScrolledByBrowser}

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for create the window, its elements, then its bar

                return:
                    QtDrawnWidget (None if the window can not be created)
        """
        window = GraphicWindow.create_widget(self, parentWidget)

        if window is not None:
            self._sideBar = self.create_side_bar()
            self._sideBarHandle = GraphicElement.get_element_class("SideBarHandle")(elementName="sideBarHandle", readOnly=False)
            self._sideBarHandle.set_change_method(self.receive_handle)
            self._sideBar.create_widget(window)
            self._sideBarHandle.create_widget(window)
            self._topPanelHandle = GraphicElement.get_element_class("TopPanelHandle")(elementName="topPanelHandle", elementIsVisible=self._topPanelMethod is not None, readOnly=False)
            # later: the panel takes the place of the handle under the finger
            self._topPanelHandle.set_change_method(lambda value: QtTool.call_in_window(self._topPanelMethod))
            self._topPanelHandle.create_widget(window)
            self.update_side_bar()
            self.on_resize(*QtTool.get_widget_size(window))

        return window

    def create_side_bar(self):
        """
            method used by create_widget for create the bar, written again by a window which has another bar

                return:
                    SideBar
        """
        return GraphicElement.get_element_class("SideBar")(elementName="sideBar", readOnly=False)

    def remove_widget(self):
        """
            method used for remove the window, its bar and its elements

                return:
                    bool (False if the window is not created)
        """
        self.hide_cover()
        self.hide_keyboard()

        if self._sideBar is not None:
            self._sideBar.remove_widget()
            self._sideBarHandle.remove_widget()
            self._topPanelHandle.remove_widget()
            self._sideBar = None
            self._sideBarHandle = None
            self._topPanelHandle = None

        return GraphicWindow.remove_widget(self)

    def redraw_all(self):
        """
            method used for place and draw again the window, its bar and its elements

                return:
                    None
        """
        GraphicWindow.redraw_all(self)

        if self._sideBar is not None:
            self._sideBar.redraw_all()
            self._sideBarHandle.redraw()
            self._topPanelHandle.redraw()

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
                for key in ["windowPages", "windowPage", "sideBarIsVisible"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicWindow.update(self, updateData):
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
            superData = GraphicWindow.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'windowPages': self.windowPages,
                    'windowPage': self.windowPage,
                    'sideBarIsVisible': self.sideBarIsVisible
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
                    self.windowPages = data['windowPages']
                    self.windowPage = data['windowPage']
                    self.sideBarIsVisible = data['sideBarIsVisible']

                    if GraphicWindow.from_dict(self, data):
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
            return (f"{GraphicWindow.__str__(self)}\
                windowPages: {self.windowPages}\n\
                windowPage: {self.windowPage}\n\
                sideBarIsVisible: {self.sideBarIsVisible}\n")
        else:
            return NOT_CONFORM_TEXT
